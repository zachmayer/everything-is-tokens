---
url: https://arxiv.org/abs/2611.19217v1
published: 2026-11-14T07:21:46+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Legendrian surgery on the unit cotangent bundle of the Klein bottle and infinitely many Stein fillings

We show that a single Legendrian surgery on the canonical contact structure of the unit cotangent bundle $ST^{*}K$ of the Klein bottle $K$ produces a planar contact $3$–manifold $(Y,\xi)$ with infinitely many pairwise non-homeomorphic Stein fillings. The fillings are obtained from the disk cotangent bundle $DT^{*}K$ by attaching a single Weinstein $2$–handle along the images of one Legendrian knot under the powers of a contactomorphism of $(ST^{*}K,\xi_{\mathrm{can}})$, no positive power of which extends over $DT^{*}K$. The construction takes place in a planar open book of $(ST^{*}K,\xi_{\mathrm{can}})$, and $(Y,\xi)$ is contactomorphic to Baykur’s recent example of a planar contact $3$–manifold with infinitely many Stein fillings. Since $(ST^{*}K,\xi_{\mathrm{can}})$ has a unique minimal symplectic filling up to homeomorphism, finiteness of fillings is not preserved under Legendrian surgery, even for planar contact $3$–manifolds. The same construction gives the planar contact $3$–manifolds with infinitely many rational homology ball Stein fillings found earlier by the author.

## 1. Introduction

Baykur [3] constructed a planar contact $3$–manifold, supported by the open book $(\Sigma_{0}^{6},t_{d}B)$ with $B=t_{u}t_{v}t_{w}t_{z}$, where $u,v,w,z,d$ are the curves of Fig. 4, and $t_{c}$ denotes the right-handed Dehn twist along a simple closed curve $c$. We use functional notation for products in the mapping class group, so that $t_{a}t_{b}$ means that we first apply $t_{b}$. Here $\Sigma_{0}^{6}$ is the disk with holes $\delta_{1},\ldots,\delta_{5}$, numbered from left to right, and outer boundary $\delta_{0}$. Baykur’s Stein fillings $X^{\mathrm{B}}_{n}$, $n\geq 0$, are the Lefschetz fibrations of the positive factorizations $t_{d}\,t_{\alpha}^{n}Bt_{\alpha}^{-n}$, where $\alpha$ is the curve of Fig. 2, whose Dehn twist commutes with $B$, and they are pairwise non-homeomorphic since $\pi_{1}(X^{\mathrm{B}}_{n})\cong\mathbb{Z}/(2n+1)\rtimes_{-1}\mathbb{Z}$. In [19] we identified the smooth topology of Baykur’s example, showed that the Lefschetz fibration of the factorization $B$ is diffeomorphic to the disk cotangent bundle $DT^{*}K$ of the Klein bottle $K$, and constructed further fillings and rational homology ball fillings of related planar contact $3$–manifolds.

In this paper we show that Baykur’s construction can be carried out directly on the canonical contact structure of the unit cotangent bundle $ST^{*}K$, the boundary of $DT^{*}K$, and that this explains the infinitely many fillings geometrically. Let $(\Sigma_{0}^{6},B^{\prime})$, with $B^{\prime}=t_{V_{0}}t_{V_{1}}t_{V_{2}}t_{V_{3}}$, be the planar open book of Oba and the author [17, Theorem 3.7] supporting $(ST^{*}K,\xi_{\mathrm{can}})$. Its Lefschetz fibration is Johns’ exact symplectic Lefschetz fibration on $DT^{*}K$ [13], and its vanishing cycles $V_{0},V_{1},V_{2},V_{3}$, in the notation of [14, Figure 1], are shown in Fig. 2. Let $\beta$ be the round curve enclosing $\delta_{3}$ and $\delta_{4}$, shown in Fig. 2, and let $\sigma_{i}$ denote the half twist interchanging $\delta_{i}$ and $\delta_{i+1}$ (Section 2). We consider the curves

$$d^{\prime}=\sigma_{2}(\beta),\qquad\alpha^{\prime}=\sigma_{1}\sigma_{2}(\beta),$$

shown in Fig. 2. We use primes because $B^{\prime}$, $d^{\prime}$ and $\alpha^{\prime}$ correspond to Baykur’s $B$, $d$ and $\alpha$: there is a diffeomorphism $g$ of the page $\Sigma_{0}^{6}$ with $gBg^{-1}=B^{\prime}$, $g(d)=d^{\prime}$ and $g(\alpha)=\alpha^{\prime}$ (Section 4).

Our main result is the following.

###### Theorem 1.1.

- (1) The Dehn twist $t_{\alpha^{\prime}}$ commutes with $B^{\prime}$, and it induces a contactomorphism $\psi$ of $(ST^{*}K,\xi_{\mathrm{can}})$.

- (2) Let $(Y,\xi)$ be the contact $3$–manifold obtained from $(ST^{*}K,\xi_{\mathrm{can}})$ by Legendrian surgery along a page realization of $d^{\prime}$. For every $n\geq 0$, the Stein domain

  $$X_{n}=DT^{*}K\cup h_{\psi^{-n}(d^{\prime})},$$

  obtained by attaching a Weinstein $2$–handle along the image of this Legendrian knot under $\psi^{-n}$, is a Stein filling of $(Y,\xi)$, and $\pi_{1}(X_{n})\cong\mathbb{Z}/(2n+1)\rtimes_{-1}\mathbb{Z}$. In particular the fillings $X_{n}$ are pairwise non-homeomorphic, and no positive power of $\psi$ extends over $DT^{*}K$, even as a homeomorphism.

- (3) The contact $3$–manifold $(Y,\xi)$ is contactomorphic to Baykur’s planar contact $3$–manifold, and $X_{n}$ is diffeomorphic to Baykur’s filling $X^{\mathrm{B}}_{n}$ for every $n\geq 0$.

Here $DT^{*}K$ carries the Stein structure of the Lefschetz fibration of $(\Sigma_{0}^{6},B^{\prime})$, transported by the diffeomorphism constructed in the proof, which is compatible with the boundary contact structures. We expect it to be deformation equivalent to the canonical one (Remark 3.1). The $2$–handle is attached with framing one less than the page framing. In the proof we show that $(Y,\xi)$ is supported by the open book $(\Sigma_{0}^{6},t_{d^{\prime}}B^{\prime})$, and that $X_{n}$ is the Lefschetz fibration of the positive factorization $t_{d^{\prime}}\,t_{\alpha^{\prime}}^{n}B^{\prime}t_{\alpha^{\prime}}^{-n}$ of $t_{d^{\prime}}B^{\prime}$. In particular, $X_{0}$ is the Lefschetz fibration of $t_{d^{\prime}}B^{\prime}=t_{d^{\prime}}t_{V_{0}}t_{V_{1}}t_{V_{2}}t_{V_{3}}$. The point of Theorem 1.1 is that it takes place on $(ST^{*}K,\xi_{\mathrm{can}})$ itself. Part (1) follows from $B^{\prime}(\alpha^{\prime})=\alpha^{\prime}$, which we see by following $\alpha^{\prime}$ through the four twists of $B^{\prime}$ (Lemma 2.1), and part (2) uses Johns’ theorem and a computation of fundamental groups (Lemma 2.2). For part (3) we show that Baykur’s factorization $B$ becomes $B^{\prime}$ after three Hurwitz moves and a diffeomorphism $g$ of the page with $g(d)=d^{\prime}$ and $g(\alpha)=\alpha^{\prime}$ (Section 4).

The monodromy of the canonical open book of $ST^{*}K$ also satisfies a lantern-type relation, which comes from an arrangement of five real lines with two triple points (Proposition 2.3):

$$t_{V_{0}}t_{V_{1}}t_{V_{2}}t_{V_{3}}\,t_{\alpha^{\prime}}t_{\beta^{\prime}}=t_{\delta_{0}}\,t_{\delta_{1}}^{2}t_{\delta_{2}}^{2}\,t_{\delta_{3}}\,t_{\delta_{4}}^{2}t_{\delta_{5}}^{2},$$

where $\beta^{\prime}$ is the curve of Fig. 2, disjoint from $\alpha^{\prime}$. It is Baykur’s generalized lantern relation [3, Lemma 3] transported by $g$ (Remark 4.3). Thus $B^{\prime}$ is a product of boundary twists composed with negative Dehn twists along the two disjoint curves $\alpha^{\prime}$ and $\beta^{\prime}$. Since boundary twists are central, this gives another explanation of Theorem 1.1(1).

*A geometric point of view on the fillings.* Part (2) replaces the list of positive factorizations by a single geometric picture with three ingredients: a fixed filling, a Legendrian knot, and a contact mapping class. The fixed filling is $DT^{*}K$. By Li and the author [14, Corollary 1.2], every minimal weak symplectic filling of $(ST^{*}K,\xi_{\mathrm{can}})$ is homeomorphic to $DT^{*}K$. The Legendrian knot is a page realization of $d^{\prime}$, and the contact mapping class is $\psi$. Since $\psi$ is a contactomorphism, Legendrian surgery along every translate produces the same contact manifold $(Y,\xi)$, and the pairwise non-isomorphic fundamental groups show that the framed attaching knots are inequivalent under boundary diffeomorphisms that extend over the fixed filling. From this point of view, the infinitely many fillings are produced by the gap between the contact mapping class group of the boundary and the subgroup of mapping classes that extend over the filling. As a consequence, we obtain the following.

###### Corollary 1.2.

There is a Stein fillable planar contact $3$–manifold with a unique minimal weak symplectic filling, up to homeomorphism, such that a single Legendrian surgery on it yields a contact $3$–manifold with infinitely many Stein fillings, up to homeomorphism. In particular, finiteness of minimal symplectic fillings is not preserved under Legendrian surgery, even within planar contact $3$–manifolds.

In fact $\psi$ has infinite order in the smooth mapping class group of $ST^{*}K$, and no nontrivial power of $\psi$ is isotopic to the restriction of a homeomorphism of $DT^{*}K$ (Corollary 3.3).

*Rational homology ball fillings.* The planar contact $3$–manifolds $(Y_{m},\xi_{m})$ and $(Y^{\prime}_{m},\xi^{\prime}_{m})$, $m\geq 1$, of [19, Theorem 1.1] are supported by the open books $(\Sigma_{0}^{6},t_{d_{m}}B)$ and $(\Sigma_{0}^{6},t_{d^{\prime}_{m}}B)$, which differ from Baykur’s only in the curve $d$. (The prime in $d^{\prime}_{m}$ and $Y^{\prime}_{m}$ is the notation of [19], and it is unrelated to the primes in $B^{\prime}$, $d^{\prime}$ and $\alpha^{\prime}$.) The same construction applies to them.

###### Corollary 1.3.

For every $m\geq 1$, the contact $3$–manifolds $(Y_{m},\xi_{m})$ and $(Y^{\prime}_{m},\xi^{\prime}_{m})$ are obtained from $(ST^{*}K,\xi_{\mathrm{can}})$ by a single Legendrian surgery, along page realizations of $g(d_{m})$ and $g(d^{\prime}_{m})$, where $g$ is the diffeomorphism of the page of Lemma 4.1, and their pairwise non-homeomorphic rational homology ball Stein fillings $X_{m,n}$ and $X^{\prime}_{m,n}$, $n\geq 0$, of [19, Theorem 1.1] are diffeomorphic to $DT^{*}K\cup h_{\psi^{-n}(g(d_{m}))}$ and $DT^{*}K\cup h_{\psi^{-n}(g(d^{\prime}_{m}))}$, respectively. In particular, a single Legendrian surgery on a contact $3$–manifold with a unique minimal weak symplectic filling, up to homeomorphism, can produce a contact $3$–manifold with infinitely many pairwise non-homeomorphic rational homology ball Stein fillings.

*Outline.* In Section 2 we recall the canonical contact structure $\xi_{\mathrm{can}}$ on $ST^{*}K$ and its planar open book $(\Sigma_{0}^{6},B^{\prime})$, introduce the curves $d^{\prime}$, $\alpha^{\prime}$ and $\beta^{\prime}$, and prove that $t_{\alpha^{\prime}}$ commutes with $B^{\prime}$ (Lemma 2.1). We also compute the fundamental groups needed later (Lemma 2.2). In Section 2.3 we state a lantern-type relation for $B^{\prime}$ (Proposition 2.3), which comes from an arrangement of real lines, and we show that the second configuration of vanishing cycles left open in [14] occurs (Remark 2.4). In Section 3 we prove parts (1) and (2) of Theorem 1.1 and Corollary 1.2, extend the construction to arbitrary page curves (Proposition 3.2), and derive the consequence for the mapping class groups of $ST^{*}K$ (Corollary 3.3). In Section 4 we relate Baykur’s factorization to $B^{\prime}$ by Hurwitz moves and a diffeomorphism of the page, which proves Theorem 1.1(3), and we deduce Corollary 1.3. In Section 5 we give a Stein diagram for the underlying smooth manifold of a related filling $W_{0}$, and we state a conjecture. In Appendix A we give two proofs of Proposition 2.3.

*Declaration on the use of AI.* In the preparation of this paper the author used LLM tools for drawing the figures in TikZ from the author’s own diagrams, and for editing the text to improve the presentation. The author takes full responsibility for the content of the paper.

## 2. The open book of $ST^{*}K$

### 2.1. The canonical contact structure

Let $\Sigma$ be a closed surface, orientable or not, and let $\pi\colon T^{*}\Sigma\to\Sigma$ be its cotangent bundle. The canonical $1$–form $\lambda_{\mathrm{can}}$ on $T^{*}\Sigma$ is defined at a covector $p\in T^{*}_{q}\Sigma$ by $\lambda_{\mathrm{can}}(v)=p(d\pi(v))$, and in local coordinates $(q_{1},q_{2})$ on $\Sigma$, with the dual fiber coordinates $(p_{1},p_{2})$, it is $\lambda_{\mathrm{can}}=p_{1}\,dq_{1}+p_{2}\,dq_{2}$. Its differential $\omega_{\mathrm{can}}=d\lambda_{\mathrm{can}}=dp_{1}\wedge dq_{1}+dp_{2}\wedge dq_{2}$ is a symplectic form, so $\omega_{\mathrm{can}}\wedge\omega_{\mathrm{can}}$ is a volume form, and $T^{*}\Sigma$ is canonically oriented even when $\Sigma$ is nonorientable. Fix a Riemannian metric on $\Sigma$, and let $DT^{*}\Sigma$ and $ST^{*}\Sigma$ be the bundles of covectors of norm at most one and exactly one. The Liouville vector field of $\lambda_{\mathrm{can}}$ is the fiberwise radial vector field $p_{1}\partial_{p_{1}}+p_{2}\partial_{p_{2}}$, which is transverse to $ST^{*}\Sigma$ and points outward. Hence $\lambda_{\mathrm{can}}$ restricts to a contact form on $ST^{*}\Sigma$, whose kernel is the canonical contact structure $\xi_{\mathrm{can}}$, and $(DT^{*}\Sigma,\omega_{\mathrm{can}})$ is an exact symplectic filling of $(ST^{*}\Sigma,\xi_{\mathrm{can}})$, with $ST^{*}\Sigma$ oriented as its boundary. Up to isotopy, $\xi_{\mathrm{can}}$ does not depend on the metric. Moreover $DT^{*}\Sigma$ carries a Stein structure inducing $\xi_{\mathrm{can}}$ on its boundary. For a nonorientable surface $\Sigma$, an explicit Stein diagram of $DT^{*}\Sigma$ can be obtained from the solution of [10, Exercise 11.2.5(a)]: Figure 12.75 there gives Stein diagrams of the disk bundles over $\mathbb{RP}^{2}$, and Figure 12.76 shows how to obtain the general case by band summing. This is worked out in [18, Figure 2], and for the Klein bottle the resulting Stein diagram of $DT^{*}K$ is shown in Fig. 6, after removing the green knot.

### 2.2. A planar open book supporting the canonical contact structure

For the closed nonorientable surface $N_{k}$ of genus $k$, Oba and the author [17, Theorem 3.7] constructed a planar open book, with page the disk with $2k+1$ holes and monodromy the product of the Dehn twists along $k+2$ curves $V_{0},\ldots,V_{k+1}$, supporting the canonical contact structure on the unit cotangent bundle $ST^{*}N_{k}$. For the Klein bottle $K=N_{2}$ this is an open book $(\Sigma_{0}^{6},B^{\prime})$ supporting $(ST^{*}K,\xi_{\mathrm{can}})$ (the monodromy $B^{\prime}$ is denoted $\phi_{2}$ there), with

$$B^{\prime}=t_{V_{0}}\,t_{V_{1}}\,t_{V_{2}}\,t_{V_{3}},$$

see also [14, Lemma 2.3].

The left of Fig. 1 shows the curves of [14, Figure 1] for $k=2$, where we write $V_{3}$ for $V_{k+1}$. The holes labeled $0,1,2,3,4$ there are our $\delta_{3},\delta_{2},\delta_{1},\delta_{4},\delta_{5}$, and the outer boundary, labeled $5$, is $\delta_{0}$. Fix a basepoint $\ast\in\delta_{0}$ and the free generators $x_{1},\ldots,x_{5}$ of $\pi_{1}(\Sigma_{0}^{6},\ast)$ shown in Fig. 2, which are the same generators of [3, Figure 2(h)]. We read products of paths from left to right. Moving the holes as indicated on the right of Fig. 1 places them in a row, and carries the curves $V_{0},\dots,V_{3}$ to those of Fig. 2. In terms of the generators $x_{1},\dots,x_{5}$, they are given by the words

$$V_{0}=x_{4}x_{3}x_{2},\qquad V_{1}=x_{2}x_{1},\qquad V_{2}=x_{5}x_{4},\qquad V_{3}=x_{5}x_{4}x_{3}x_{1}x_{4}^{-1},$$

up to conjugation and inversion.

Figure 1. Left: the curves $V_{0},\dots,V_{3}$ of [14, Figure 1] for $k=2$, with $V_{3}=V_{k+1}$. Right: moving the holes along the arrows places them in a row.

Figure 2. Top two rows: the vanishing cycles $V_{0},\dots,V_{3}$ of $B^{\prime}$, and the curves $\alpha^{\prime}$ and $\beta^{\prime}$. Bottom row: Baykur’s curves $\alpha$ and $\beta$, the curve $d^{\prime}$, and the free generators $x_{1},\dots,x_{5}$ of $\pi_{1}(\Sigma_{0}^{6},\ast)$, with $\ast\in\delta_{0}$.

We also fix the half-twist convention on $\pi_{1}(\Sigma_{0}^{6},\ast)$. With our convention for path products, the boundary of the two-hole disk containing $\delta_{i}$ and $\delta_{i+1}$ is represented by $\gamma_{i}=x_{i+1}x_{i}$. For $1\leq i\leq 4$, let $\sigma_{i}$ denote the clockwise half twist interchanging $\delta_{i}$ and $\delta_{i+1}$, with the page oriented as in Fig. 2. Its action is

$$\sigma_{i}\colon\quad x_{i}\mapsto x_{i}^{-1}x_{i+1}x_{i},\qquad x_{i+1}\mapsto x_{i},\qquad x_{j}\mapsto x_{j}\ (j\neq i,i+1).$$

Its inverse acts by

$$\sigma_{i}^{-1}\colon\quad x_{i}\mapsto x_{i+1},\qquad x_{i+1}\mapsto x_{i+1}x_{i}x_{i+1}^{-1},\qquad x_{j}\mapsto x_{j}\ (j\neq i,i+1).$$

These formulas fix $\gamma_{i}$ and satisfy $\sigma_{i}^{2}(x_{j})=\gamma_{i}^{-1}x_{j}\gamma_{i}$ for $j=i,i+1$. Thus they are compatible with the based boundary word, and $\sigma_{i}^{2}$ acts as the left-handed Dehn twist along the boundary of the disk containing $\delta_{i},\delta_{i+1}$.

A right-handed Dehn twist along the boundary of a disk containing the consecutive holes $\delta_{i},\ldots,\delta_{j}$ conjugates each of $x_{i},\ldots,x_{j}$ by the boundary word $x_{j}\cdots x_{i}$ and fixes the other generators, since $\sigma_{i}^{2}$ is the left-handed twist. In particular $\beta=x_{4}x_{3}$, and (2) gives

$$d^{\prime}=\sigma_{2}(\beta)=x_{4}x_{2},\qquad\alpha^{\prime}=\sigma_{1}\sigma_{2}(\beta)=x_{4}x_{1}\sim x_{1}x_{4},$$

where $\sim$ denotes conjugacy. We also use the curve $\beta^{\prime}$ of Fig. 2, which is disjoint from $\alpha^{\prime}$ and represents $x_{3}^{-1}x_{4}^{-1}x_{5}x_{4}x_{3}x_{2}$ up to conjugacy. Since freely homotopic essential simple closed curves on a surface are isotopic [4], identities between curves can be checked on conjugacy classes in $\pi_{1}(\Sigma_{0}^{6},\ast)$, up to inversion.

###### Lemma 2.1.

$B^{\prime}(\alpha^{\prime})=\alpha^{\prime}$ up to isotopy. Hence $t_{\alpha^{\prime}}$ commutes with $B^{\prime}$.

###### Proof.

Since $B^{\prime}t_{\alpha^{\prime}}B^{\prime-1}=t_{B^{\prime}(\alpha^{\prime})}$, the second statement follows from the first. Applying the Dehn twists $t_{V_{3}}$, $t_{V_{2}}$, $t_{V_{1}}$ and $t_{V_{0}}$ to $\alpha^{\prime}$ in turn gives the four curves of Fig. 3, each obtained from the previous one by twisting along the corresponding curve of Fig. 2. The last of them is $\alpha^{\prime}$. ∎

Figure 3. The images of $\alpha^{\prime}$ under the four twists of $B^{\prime}=t_{V_{0}}t_{V_{1}}t_{V_{2}}t_{V_{3}}$, applied from right to left (Lemma 2.1). The last curve is $\alpha^{\prime}$.

Let $X_{B^{\prime}}$ denote the total space of the Lefschetz fibration with fiber $\Sigma_{0}^{6}$ and vanishing cycles $V_{0},V_{1},V_{2},V_{3}$.

###### Lemma 2.2.

The fundamental group of $X_{B^{\prime}}$ is $Q=\langle r,b\mid brb^{-1}=r^{-1}\rangle\cong\pi_{1}(K)$, where the generators of $\pi_{1}(\Sigma_{0}^{6},\ast)$ map to

$$x_{1}\mapsto rb,\qquad x_{2}\mapsto b^{-1}r^{-1},\qquad x_{3}\mapsto r^{-1},\qquad x_{4}\mapsto b,\qquad x_{5}\mapsto b^{-1}.$$

For every $n\geq 0$, the image of the curve $t_{\alpha^{\prime}}^{-n}(d^{\prime})$ in $Q$ is conjugate to $r^{-(2n+1)}$.

###### Proof.

The fundamental group of a Lefschetz fibration over the disk is the fundamental group of its fiber divided by the normal closure of its vanishing cycles [10, §8.2]. By (1), the relation $V_{1}=1$ gives $x_{2}=x_{1}^{-1}$, the relation $V_{2}=1$ gives $x_{5}=x_{4}^{-1}$, then $V_{3}=1$ gives $x_{3}x_{1}x_{4}^{-1}=1$, i.e., $x_{3}=x_{4}x_{1}^{-1}$, and finally $V_{0}=1$ becomes $x_{4}^{2}x_{1}^{-2}=1$. So $\pi_{1}(X_{B^{\prime}})=\langle x_{1},x_{4}\mid x_{1}^{2}=x_{4}^{2}\rangle$. With $r=x_{1}x_{4}^{-1}$ and $b=x_{4}$, so that $x_{1}=rb$, the relation $x_{1}^{2}=x_{4}^{2}$ becomes $rbrb=b^{2}$, which is equivalent to $brb^{-1}=r^{-1}$. This gives the presentation $Q$ and the images of the generators. In $Q$ the element $b^{2}$ is central, and $b^{-1}r^{k}=r^{-k}b^{-1}$ for every $k\in\mathbb{Z}$.

Let $\eta=\sigma_{1}\sigma_{2}$, so that $\alpha^{\prime}=\eta(\beta)$ and $t_{\alpha^{\prime}}=\eta\,t_{\beta}\,\eta^{-1}$. By (3), $\eta^{-1}(d^{\prime})=\eta^{-1}(x_{4}x_{2})=x_{4}x_{3}x_{1}x_{3}^{-1}$. The twist $t_{\beta}^{-n}$ conjugates $x_{3}$ and $x_{4}$ by $\beta^{-n}$, where $\beta=x_{4}x_{3}$, so it maps $x_{4}x_{3}x_{1}x_{3}^{-1}$ to $\beta x_{1}\beta^{-n}x_{3}^{-1}\beta^{n}$. By (2), $\eta(x_{1})=x_{1}^{-1}x_{2}x_{1}$, $\eta(x_{3})=x_{1}$ and $\eta(x_{4})=x_{4}$, so $\eta(\beta)=x_{4}x_{1}$ and

$$t_{\alpha^{\prime}}^{-n}(d^{\prime})=(x_{4}x_{1})\,(x_{1}^{-1}x_{2}x_{1})\,(x_{4}x_{1})^{-n}\,x_{1}^{-1}\,(x_{4}x_{1})^{n}.$$

In $Q$ we have $x_{4}x_{1}\mapsto brb=r^{-1}b^{2}$, and $x_{1}^{-1}x_{2}x_{1}$ and $x_{1}^{-1}$ both map to $b^{-1}r^{-1}=rb^{-1}$. Since $b^{2}$ is central, the image is

$$(r^{-1}b^{2})(rb^{-1})(r^{n}b^{-2n})(rb^{-1})(r^{-n}b^{2n})=b^{-1}r^{n+1}b^{-1}r^{-n}b^{2}=r^{-(n+1)}b^{-2}r^{-n}b^{2}=r^{-(2n+1)}.\qed$$

### 2.3. A lantern-type relation

In this subsection we state a lantern-type relation satisfied by the monodromy $B^{\prime}$. It expresses $B^{\prime}$ as a product of boundary twists composed with negative Dehn twists along two disjoint curves $\alpha^{\prime}$ and $\beta^{\prime}$. Since boundary twists are central, this gives another reason why $t_{\alpha^{\prime}}$ commutes with $B^{\prime}$. The relation comes from an arrangement of five real lines with two triple points, by Hironaka’s construction of relations in the mapping class group from line arrangements [11], and it is Baykur’s generalized lantern relation [3, Lemma 3] transported by the diffeomorphism $g$ of Section 4 (Remark 4.3).

###### Proposition 2.3.

We have

$$B^{\prime}\,t_{\alpha^{\prime}}t_{\beta^{\prime}}=\Delta^{\prime},\qquad\Delta^{\prime}=t_{\delta_{0}}\,t_{\delta_{1}}^{2}t_{\delta_{2}}^{2}\,t_{\delta_{3}}\,t_{\delta_{4}}^{2}t_{\delta_{5}}^{2}.$$

We give two proofs of Proposition 2.3 in Appendix A. The first follows Baykur’s proof of his generalized lantern relation via a line arrangement [3, 11], and the second is a direct computation of the action on the fundamental group of the page.

###### Remark 2.4.

By Wendl [20] and Niederkrüger–Wendl [16], every minimal weak symplectic filling of $(ST^{*}K,\xi_{\mathrm{can}})$ is symplectically deformation equivalent to a Stein filling given by a positive allowable Lefschetz fibration, that is, by a positive factorization of $B^{\prime}$. Li and the author showed [14, Lemma 2.8 and Remark 2.9] that the vanishing cycles of such a factorization enclose the same holes as $V_{0},\ldots,V_{3}$, or else the holes $\{\delta_{1},\delta_{2},\delta_{3}\}$, $\{\delta_{3},\delta_{4},\delta_{5}\}$, $\{\delta_{2},\delta_{4}\}$ and $\{\delta_{1},\delta_{5}\}$, a possibility left open in [14, Remark 2.9(2)]. This second possibility does occur. Let $\sigma_{\beta^{\prime}}$ be the half twist supported in the disk bounded by $\beta^{\prime}$, interchanging $\delta_{2}$ and $\delta_{5}$. It fixes $\alpha^{\prime}$ and $\beta^{\prime}$, and it exchanges $t_{\delta_{2}}$ and $t_{\delta_{5}}$, which have the same exponent in $\Delta^{\prime}$, so by Proposition 2.3 it commutes with $B^{\prime}=\Delta^{\prime}t_{\beta^{\prime}}^{-1}t_{\alpha^{\prime}}^{-1}$. Conjugating the factorization $t_{V_{0}}t_{V_{1}}t_{V_{2}}t_{V_{3}}$ by $\sigma_{\beta^{\prime}}$ gives a positive factorization of $B^{\prime}$ whose vanishing cycles enclose the holes of the second possibility. Since it is a global conjugate, its Lefschetz fibration is isomorphic to that of $t_{V_{0}}t_{V_{1}}t_{V_{2}}t_{V_{3}}$.

## 3. The infinitely many Stein fillings

For a page curve $c$, i.e., a homologically nontrivial simple closed curve on a page, a *page realization* of $c$ is a Legendrian knot isotopic to $c$ on a (possibly slightly perturbed) page, with contact framing equal to the page framing. Such a realization exists by Honda’s Legendrian realization principle [12]. Adding the twist $t_{c}$ to the monodromy of an open book corresponds to Legendrian surgery along a page realization of $c$ [2].

###### Proof of Theorem 1.1(1) and (2).

Oba and the author considered in [17, §3.2] Johns’ exact symplectic Lefschetz fibrations on the disk cotangent bundles of the nonorientable surfaces $N_{k}$. For the Klein bottle $K=N_{2}$, the one denoted $\pi\colon(M,\omega)\to D^{2}$ there has fiber $\Sigma_{0}^{6}$ and ordered vanishing cycles $(V_{0},V_{1},V_{2},V_{3})$, so $M=X_{B^{\prime}}$, and its boundary carries the contact structure $\xi_{J}=\ker(\lambda|_{\partial M})$, where $\lambda$ is the Liouville form of $(M,\omega)$, supported by the induced open book $(\Sigma_{0}^{6},B^{\prime})$. By Johns’ theorem [13, Theorem 1.1], as recalled in [17, §3], $(M,\omega)$ is, after smoothing its corners, conformally exact symplectomorphic to $(DT^{*}K,\omega_{\mathrm{can}})$ by a map $\varphi$ with $\varphi^{*}\lambda^{\prime}=c\lambda+d\theta$, $c>0$, for a function $\theta$. Here $\lambda^{\prime}$ is the Liouville form of $DT^{*}K$, so that both $\lambda$ and $\varphi^{*}\lambda^{\prime}$ restrict to contact forms on $\partial M$. The forms $\alpha_{t}=(c\lambda+t\,d\theta)|_{\partial M}$, $t\in[0,1]$, satisfy $d\alpha_{t}=c\,d\lambda|_{\partial M}$, so $\alpha_{t}\wedge d\alpha_{t}$ is a convex combination of the positive volume forms $\alpha_{0}\wedge d\alpha_{0}$ and $\alpha_{1}\wedge d\alpha_{1}$, and each $\alpha_{t}$ is a contact form. By Gray’s theorem, after an isotopy supported in a collar of the boundary, $\varphi$ restricts to a contactomorphism from $(\partial M,\xi_{J})$ to $(ST^{*}K,\xi_{\mathrm{can}})$.

The total space $X_{B^{\prime}}$ also carries the Stein structure of the positive allowable Lefschetz fibration with vanishing cycles $V_{0},\ldots,V_{3}$ [2, 15], and its boundary contact structure is also supported by $(\Sigma_{0}^{6},B^{\prime})$. By Giroux’s uniqueness theorem [7] the two boundary contact structures are isotopic, and by Gray’s theorem this isotopy is realized by an isotopy of $\partial M$, which we extend over a collar. Composing the resulting diffeomorphism of $X_{B^{\prime}}$, isotopic to the identity, with $\varphi$, we obtain a diffeomorphism from $X_{B^{\prime}}$ to $DT^{*}K$ which restricts to a contactomorphism from the boundary of the Stein domain $X_{B^{\prime}}$ to $(ST^{*}K,\xi_{\mathrm{can}})$. We transport the Stein structure of the Lefschetz fibration to $DT^{*}K$ by this diffeomorphism. From now on we write $\varphi$ for this diffeomorphism, and $(Y_{B^{\prime}},\xi_{B^{\prime}})$ for the boundary of the Stein domain $X_{B^{\prime}}$, so that $\varphi|_{Y_{B^{\prime}}}$ is a contactomorphism from $(Y_{B^{\prime}},\xi_{B^{\prime}})$ to $(ST^{*}K,\xi_{\mathrm{can}})$.

We construct the contactomorphism $\Psi$ of $(Y_{B^{\prime}},\xi_{B^{\prime}})$ induced by $t_{\alpha^{\prime}}$. A mapping class is an isotopy class of diffeomorphisms, and to build mapping tori we fix representatives. We denote the representatives of $B^{\prime}$ and $t_{\alpha^{\prime}}$ by the same letters, and we choose them equal to the identity near the boundary, with $t_{\alpha^{\prime}}$ supported in an annular neighborhood of $\alpha^{\prime}$. The map $(x,s)\mapsto(t_{\alpha^{\prime}}(x),s)$ is a diffeomorphism from the mapping torus of $B^{\prime}$ to the mapping torus of $t_{\alpha^{\prime}}B^{\prime}t_{\alpha^{\prime}}^{-1}$. Since $t_{\alpha^{\prime}}B^{\prime}t_{\alpha^{\prime}}^{-1}=B^{\prime}$ as mapping classes by Lemma 2.1, these two diffeomorphisms are isotopic rel $\partial\Sigma_{0}^{6}$, and such an isotopy induces a diffeomorphism between their mapping tori carrying pages to pages. The composite, extended by the identity on the binding, is a diffeomorphism $\Psi_{0}$ of $Y_{B^{\prime}}$ which preserves the open book, mapping each page to a page and the binding to itself and preserving their orientations. We choose the isotopy so that the identification of the mapping tori is the identity on a reference page, so that $\Psi_{0}$ restricts to $t_{\alpha^{\prime}}$ on that page. Hence $(\Psi_{0})_{*}\xi_{B^{\prime}}$ is again supported by $(\Sigma_{0}^{6},B^{\prime})$, so it is isotopic to $\xi_{B^{\prime}}$ by Giroux’s uniqueness theorem [7]. Composing $\Psi_{0}$ with the diffeomorphism given by Gray’s theorem along such an isotopy yields a contactomorphism $\Psi$ of $(Y_{B^{\prime}},\xi_{B^{\prime}})$, smoothly isotopic to $\Psi_{0}$. Let $\psi$ be the contactomorphism of $(ST^{*}K,\xi_{\mathrm{can}})$ obtained by transporting $\Psi$ by $\varphi|_{Y_{B^{\prime}}}$. This proves part (1).

For part (2), let $L$ be a page realization of $d^{\prime}$, and let $j$ denote the framed embedding, into $Y_{B^{\prime}}$, of a neighborhood of a copy of $d^{\prime}$ on the reference page, with framing one less than the page framing. Since $\Psi_{0}$ maps pages to pages and preserves page framings, $\Psi_{0}^{-n}\circ j$ is the framed embedding of a copy of $t_{\alpha^{\prime}}^{-n}(d^{\prime})$ on a page, again with framing one less than the page framing. Since $\Psi$ is smoothly isotopic to $\Psi_{0}$, the framed embedding $\Psi^{-n}\circ j$ is framed isotopic to $\Psi_{0}^{-n}\circ j$. Attaching a $2$–handle to $X_{B^{\prime}}$ along $\Psi^{-n}\circ j$ therefore gives, as a smooth manifold, the Lefschetz fibration with vanishing cycles $t_{\alpha^{\prime}}^{-n}(d^{\prime}),V_{0},\ldots,V_{3}$, which is the Lefschetz fibration of the positive factorization

$$P^{\prime}_{n}=t_{d^{\prime}}\,t_{\alpha^{\prime}}^{n}B^{\prime}t_{\alpha^{\prime}}^{-n}$$

of $t_{d^{\prime}}B^{\prime}$, conjugated by $t_{\alpha^{\prime}}^{-n}$. Transporting by $\varphi$, and writing again $L$ and $j$ for the transports of $L$ and $j$ to $ST^{*}K$, the Stein domain $X_{n}=DT^{*}K\cup h_{\psi^{-n}(L)}$ is obtained by attaching a Weinstein $2$–handle along the Legendrian knot $\psi^{-n}(L)$, whose contact framing is the image of the page framing of $L$. So the handle is attached along $\psi^{-n}\circ j$, and $X_{n}$ is diffeomorphic to the Lefschetz fibration of $P^{\prime}_{n}$. Since $\psi$ is a contactomorphism, Legendrian surgery along $\psi^{-n}(L)$ gives the same contact manifold as Legendrian surgery along $L$, namely $(Y,\xi)$, which is supported by $(\Sigma_{0}^{6},t_{d^{\prime}}B^{\prime})$. Hence each $X_{n}$ is a Stein filling of $(Y,\xi)$.

By Lemma 2.2, $\pi_{1}(X_{n})\cong Q/N(r^{2n+1})$, where $N(S)$ denotes the normal closure of $S$, and this group is $\mathbb{Z}/(2n+1)\rtimes_{-1}\mathbb{Z}$ by [19, Lemma 4.6]. For $n\geq 1$ it is not isomorphic to $\pi_{1}(X_{0})\cong\mathbb{Z}$, since it has torsion, and the groups for different $n$ have torsion subgroups of different orders. So the $X_{n}$ are pairwise non-homeomorphic. Finally, suppose that $\psi^{n}$, for some $n\geq 1$, extends to a homeomorphism $F$ of $DT^{*}K$. Then $F\circ\psi^{-n}\circ j=j$ on the boundary, so $F$ together with the identity on the attached handle is a homeomorphism from $X_{n}$ to $X_{0}$, a contradiction. Hence no positive power of $\psi$ extends over $DT^{*}K$, even as a homeomorphism. ∎

###### Remark 3.1.

We expect the Stein structure on $X_{B^{\prime}}$ given by the Lefschetz fibration [2, 15] to be deformation equivalent to $(DT^{*}K,\omega_{\mathrm{can}})$. Here and below, deformation equivalence of Stein or Weinstein domains is in the sense of [8], i.e., a Weinstein homotopy of the underlying Weinstein structures, allowing birth–death of critical points. Johns’ theorem gives a conformally exact symplectomorphism, which is what we use, but not a Weinstein deformation equivalence, and we do not claim one here. Only the smooth identification of $X_{B^{\prime}}$ with $DT^{*}K$ and the identification of the boundary contact structures enter the proof of Theorem 1.1.

###### Proof of Corollary 1.2.

By [14, Corollary 1.2], $(ST^{*}K,\xi_{\mathrm{can}})$ has a unique minimal weak symplectic filling up to homeomorphism, and it is planar, supported by $(\Sigma_{0}^{6},B^{\prime})$. By Theorem 1.1(2), a single Legendrian surgery on it gives $(Y,\xi)$, which has infinitely many pairwise non-homeomorphic Stein fillings. Stein fillings are exact, and hence minimal, so $(Y,\xi)$ has infinitely many minimal symplectic fillings up to homeomorphism. ∎

The attaching knots are not cotangent-circle fibers: by Lemma 2.2, the curve $\psi^{-n}(d^{\prime})$ represents $r^{-(2n+1)}$ in $\pi_{1}(DT^{*}K)\cong Q$, an element of infinite order, whereas a fiber bounds a disk in $DT^{*}K$.

The proof of Theorem 1.1(2) uses the curve $d^{\prime}$ only as a page curve. For a page curve $c$, let $(Y^{B^{\prime}}_{c},\xi^{B^{\prime}}_{c})$ be the contact $3$–manifold supported by the open book $(\Sigma_{0}^{6},t_{c}B^{\prime})$, and let $X^{B^{\prime}}_{n}(c)$ be the Lefschetz fibration of the positive factorization $t_{c}\,t_{\alpha^{\prime}}^{n}B^{\prime}t_{\alpha^{\prime}}^{-n}$ of $t_{c}B^{\prime}$, $n\geq 0$.

###### Proposition 3.2.

For every page curve $c$, the contact $3$–manifold $(Y^{B^{\prime}}_{c},\xi^{B^{\prime}}_{c})$ is obtained from $(ST^{*}K,\xi_{\mathrm{can}})$ by Legendrian surgery along a page realization of $c$, and $X^{B^{\prime}}_{n}(c)\cong DT^{*}K\cup h_{\psi^{-n}(c)}$ for every $n\geq 0$, where the $2$–handle is attached with framing one less than the page framing.

###### Proof.

The proof of Theorem 1.1(2), with $d^{\prime}$ replaced by $c$, applies verbatim. ∎

The non-extension statement of Theorem 1.1(2) has the following consequence for the mapping class groups of $ST^{*}K$.

###### Corollary 3.3.

The contactomorphism $\psi$ has infinite order in the contact mapping class group of $(ST^{*}K,\xi_{\mathrm{can}})$, and even in the smooth mapping class group of $ST^{*}K$. More precisely, for every $k\neq 0$, the diffeomorphism $\psi^{k}$ is not isotopic, through homeomorphisms, to the restriction of a homeomorphism of $DT^{*}K$.

###### Proof.

Suppose that $\psi^{k}$, $k\neq 0$, is isotopic to the restriction of a homeomorphism $F$ of $DT^{*}K$. Replacing $k$ by $-k$ and $F$ by $F^{-1}$ if necessary, we may assume that $k\geq 1$. Using the isotopy in a collar of $ST^{*}K=\partial DT^{*}K$, we modify $F$ to a homeomorphism of $DT^{*}K$ whose restriction to the boundary is $\psi^{k}$, which contradicts Theorem 1.1(2). Taking $F$ to be the identity, $\psi^{k}$ is not isotopic to the identity for $k\neq 0$, so $\psi$ has infinite order in the smooth mapping class group of $ST^{*}K$. Since contactomorphisms which are contact isotopic are smoothly isotopic, $\psi$ also has infinite order in the contact mapping class group. ∎

## 4. Relation with Baykur’s example

Figure 4. Baykur’s curves $u,v,w,z,d$ on the page $\Sigma_{0}^{6}$.

In this section we prove Theorem 1.1(3). In the generators of Fig. 2, Baykur’s curves are $u=x_{3}x_{2}$, $v=x_{5}x_{4}x_{2}$, $w=x_{5}x_{4}x_{3}x_{2}x_{1}x_{2}^{-1}x_{4}^{-1}$, $z=x_{4}x_{2}x_{1}x_{2}^{-1}$ and $d=x_{3}x_{1}$, up to conjugation [3], and $\alpha=x_{2}x_{1}$ and $\beta=x_{4}x_{3}$ are the round curves of Fig. 2. Baykur’s generalized lantern relation [3, Lemma 3] is $Bt_{\alpha}t_{\beta}=\Delta$, with $\Delta=t_{\delta_{0}}t_{\delta_{1}}^{2}t_{\delta_{2}}^{2}t_{\delta_{3}}^{2}t_{\delta_{4}}^{2}t_{\delta_{5}}$, and it gives $[B,t_{\alpha}]=1$. We write $(Y_{B},\xi_{B})$ for the contact $3$–manifold supported by the open book $(\Sigma_{0}^{6},B)$. The two factorizations $B=t_{u}t_{v}t_{w}t_{z}$ and $B^{\prime}=t_{V_{0}}t_{V_{1}}t_{V_{2}}t_{V_{3}}$ are not related by a diffeomorphism of the page carrying vanishing cycles to vanishing cycles: $V_{1}$ and $V_{2}$ are disjoint, whereas any two of $u,v,w,z$ intersect. They become so related after three Hurwitz moves. All that is needed are the following identities between curves, where $\beta^{\prime}$ is the curve of Fig. 2.

###### Lemma 4.1.

Let

$$g=\sigma_{\alpha^{\prime}}\,\sigma_{3}^{-1}\sigma_{2}^{-1}\sigma_{4},\qquad\sigma_{\alpha^{\prime}}=\sigma_{1}\sigma_{2}\,\sigma_{3}^{-1}\,\sigma_{2}^{-1}\sigma_{1}^{-1},$$

in functional order, with $\sigma_{i}$ as in (2). Here $\sigma_{\alpha^{\prime}}$ is the counterclockwise half twist supported in the disk bounded by $\alpha^{\prime}=\sigma_{1}\sigma_{2}(\beta)$, interchanging $\delta_{1}$ and $\delta_{4}$, since it is conjugate to $\sigma_{3}^{-1}$. Then $g$ acts on $\pi_{1}(\Sigma_{0}^{6},\ast)$ by

$$\displaystyle x_{1}\mapsto x_{4},\qquad x_{2}\mapsto x_{4}x_{1}x_{4}^{-1},\qquad x_{3}\mapsto x_{4}x_{2}x_{4}^{-1},\qquad x_{5}\mapsto x_{4}x_{3}x_{4}^{-1},$$

$$\displaystyle x_{4}\mapsto x_{4}x_{3}^{-1}x_{4}^{-1}\,x_{5}\,x_{4}x_{3}x_{4}^{-1}.$$

Moreover, $g$ is the identity on $\delta_{0}$, permutes the holes by $\delta_{1}\mapsto\delta_{4}$, $\delta_{2}\mapsto\delta_{1}$, $\delta_{3}\mapsto\delta_{2}$, $\delta_{4}\mapsto\delta_{5}$, $\delta_{5}\mapsto\delta_{3}$, and, up to isotopy,

$$\displaystyle g(d)=d^{\prime},\qquad g(\alpha)=\alpha^{\prime},\qquad g(\beta)=\beta^{\prime},$$

$$\displaystyle g(u)=V_{1},\qquad g(v)=V_{3},\qquad g\bigl(t_{v}(z)\bigr)=V_{2},\qquad g\bigl(t_{u}t_{v}(w)\bigr)=V_{0}.$$

###### Proof.

As explained in Section 2, it suffices to compare conjugacy classes in $\pi_{1}(\Sigma_{0}^{6},\ast)=F(x_{1},\dots,x_{5})$, up to inversion. Since $g$ is the identity on $\delta_{0}\ni\ast$, it induces an automorphism of this group, and since only identities between curves are asserted, nothing is lost in passing to $\pi_{1}$: the action of the mapping class group on $\pi_{1}(\Sigma_{0}^{6},\ast)$ fails to detect only twists along the inner boundary components, which play no role here.

We first compute the action of $g$. Composing the formulas (2)–(3) one factor at a time, from the right, we obtain the following automorphisms, where generators not listed are fixed:

$$\displaystyle\sigma_{1}^{-1}\colon \displaystyle\quad x_{1}\mapsto x_{2},\quad x_{2}\mapsto x_{2}x_{1}x_{2}^{-1},$$

$$\displaystyle\sigma_{2}^{-1}\sigma_{1}^{-1}\colon \displaystyle\quad x_{1}\mapsto x_{3},\quad x_{2}\mapsto x_{3}x_{1}x_{3}^{-1},\quad x_{3}\mapsto x_{3}x_{2}x_{3}^{-1},$$

$$\displaystyle\sigma_{3}^{-1}\sigma_{2}^{-1}\sigma_{1}^{-1}\colon \displaystyle\quad x_{1}\mapsto x_{4},\quad x_{2}\mapsto x_{4}x_{1}x_{4}^{-1},\quad x_{3}\mapsto x_{4}x_{2}x_{4}^{-1},\quad x_{4}\mapsto x_{4}x_{3}x_{4}^{-1},$$

$$\displaystyle\sigma_{2}\sigma_{3}^{-1}\sigma_{2}^{-1}\sigma_{1}^{-1}\colon \displaystyle\quad x_{1}\mapsto x_{4},\quad x_{2}\mapsto x_{4}x_{1}x_{4}^{-1},\quad x_{3}\mapsto x_{4}x_{2}^{-1}x_{3}x_{2}x_{4}^{-1},\quad x_{4}\mapsto x_{4}x_{2}x_{4}^{-1},$$

$$\displaystyle\sigma_{\alpha^{\prime}}\colon \displaystyle\quad x_{1}\mapsto x_{4},\quad x_{2}\mapsto x_{4}x_{1}^{-1}x_{2}x_{1}x_{4}^{-1},\quad x_{3}\mapsto x_{4}x_{1}^{-1}x_{3}x_{1}x_{4}^{-1},\quad x_{4}\mapsto x_{4}x_{1}x_{4}^{-1}.$$

For example, in the second line, $\sigma_{2}^{-1}\sigma_{1}^{-1}(x_{2})$ is obtained by applying $\sigma_{2}^{-1}$ to $\sigma_{1}^{-1}(x_{2})=x_{2}x_{1}x_{2}^{-1}$, which gives $x_{3}x_{1}x_{3}^{-1}$. Similarly,

$$\displaystyle\sigma_{4}\colon \displaystyle\quad x_{4}\mapsto x_{4}^{-1}x_{5}x_{4},\quad x_{5}\mapsto x_{4},$$

$$\displaystyle\sigma_{2}^{-1}\sigma_{4}\colon \displaystyle\quad x_{2}\mapsto x_{3},\quad x_{3}\mapsto x_{3}x_{2}x_{3}^{-1},\quad x_{4}\mapsto x_{4}^{-1}x_{5}x_{4},\quad x_{5}\mapsto x_{4},$$

$$\displaystyle\sigma_{3}^{-1}\sigma_{2}^{-1}\sigma_{4}\colon \displaystyle\quad x_{2}\mapsto x_{4},\quad x_{3}\mapsto x_{4}x_{2}x_{4}^{-1},\quad x_{4}\mapsto x_{4}x_{3}^{-1}x_{4}^{-1}x_{5}x_{4}x_{3}x_{4}^{-1},\quad x_{5}\mapsto x_{4}x_{3}x_{4}^{-1}.$$

Finally $g=\sigma_{\alpha^{\prime}}\circ(\sigma_{3}^{-1}\sigma_{2}^{-1}\sigma_{4})$, so $g(x_{i})$ is obtained by applying $\sigma_{\alpha^{\prime}}$ to the image of $x_{i}$ in the last line. This gives $g(x_{1})=\sigma_{\alpha^{\prime}}(x_{1})=x_{4}$, $g(x_{2})=\sigma_{\alpha^{\prime}}(x_{4})=x_{4}x_{1}x_{4}^{-1}$,

$$g(x_{3})=\sigma_{\alpha^{\prime}}(x_{4}x_{2}x_{4}^{-1})=(x_{4}x_{1}x_{4}^{-1})(x_{4}x_{1}^{-1}x_{2}x_{1}x_{4}^{-1})(x_{4}x_{1}^{-1}x_{4}^{-1})=x_{4}x_{2}x_{4}^{-1},$$

and in the same way, since $\sigma_{\alpha^{\prime}}(x_{3})=x_{4}x_{1}^{-1}x_{3}x_{1}x_{4}^{-1}$,

$$g(x_{5})=\sigma_{\alpha^{\prime}}(x_{4}x_{3}x_{4}^{-1})=(x_{4}x_{1}x_{4}^{-1})(x_{4}x_{1}^{-1}x_{3}x_{1}x_{4}^{-1})(x_{4}x_{1}^{-1}x_{4}^{-1})=x_{4}x_{3}x_{4}^{-1}.$$

Writing $x_{4}x_{3}^{-1}x_{4}^{-1}x_{5}x_{4}x_{3}x_{4}^{-1}=(x_{4}x_{3}x_{4}^{-1})^{-1}\,x_{5}\,(x_{4}x_{3}x_{4}^{-1})$ and using $\sigma_{\alpha^{\prime}}(x_{5})=x_{5}$, we get $g(x_{4})=g(x_{5})^{-1}\,x_{5}\,g(x_{5})=x_{4}x_{3}^{-1}x_{4}^{-1}x_{5}x_{4}x_{3}x_{4}^{-1}$, as claimed.

The classes of the curves involved are

$$\displaystyle\alpha=x_{2}x_{1},\qquad\beta=x_{4}x_{3},\qquad u=x_{3}x_{2},\qquad v=x_{5}x_{4}x_{2},$$

$$\displaystyle t_{v}(z)=x_{5}^{-1}x_{1}x_{5}\,x_{4},\qquad t_{u}t_{v}(w)=x_{1}x_{5}x_{3},\qquad\alpha^{\prime}=x_{1}x_{4},\qquad\beta^{\prime}=x_{4}^{-1}x_{5}x_{4}\,x_{3}x_{2}x_{3}^{-1},$$

$$\displaystyle V_{0}=x_{4}x_{3}x_{2},\qquad V_{1}=x_{2}x_{1},\qquad V_{2}=x_{5}x_{4},\qquad V_{3}=x_{5}x_{4}x_{3}x_{1}x_{4}^{-1}.$$

The curves $t_{v}(z)$ and $t_{u}t_{v}(w)$, obtained from the curves of Fig. 4 by twisting $z$ along $v$, and $w$ along $v$ and then along $u$, are shown in Fig. 5, from which their classes are read off. These two classes can also be computed algebraically, with the description of round twists in Section 2. Thus $t_{u}$ conjugates $x_{2},x_{3}$ by $u=x_{3}x_{2}$. Let $\rho$ be the boundary of the disk containing $\delta_{3},\delta_{4},\delta_{5}$, represented by $x_{5}x_{4}x_{3}$. Then $\sigma_{2}(\rho)=x_{5}x_{4}x_{2}=v$, so $t_{v}=\sigma_{2}\,t_{\rho}\,\sigma_{2}^{-1}$. Composing $\sigma_{2}^{-1}$, then $t_{\rho}$, which conjugates $x_{3},x_{4},x_{5}$ by $\rho$, and then $\sigma_{2}$, one finds that $t_{v}$ fixes $x_{1}$, conjugates $x_{2},x_{4},x_{5}$ by $v=x_{5}x_{4}x_{2}$, and maps $x_{3}$ to $(x_{5}x_{4}x_{2}x_{4}^{-1}x_{5}^{-1}x_{2}^{-1})\,x_{3}\,(x_{5}x_{4}x_{2}x_{4}^{-1}x_{5}^{-1}x_{2}^{-1})^{-1}$. Substituting into $z=x_{4}x_{2}x_{1}x_{2}^{-1}$ and $w=x_{5}x_{4}x_{3}x_{2}x_{1}x_{2}^{-1}x_{4}^{-1}$ and freely reducing gives $t_{v}(w)=x_{5}x_{4}x_{3}x_{2}x_{1}x_{5}x_{2}^{-1}x_{4}^{-1}x_{5}^{-1}$, and then applying $t_{u}$, which conjugates $x_{2},x_{3}$ by $u=x_{3}x_{2}$ and fixes the other generators, gives

$$\displaystyle t_{v}(z)=(x_{5}x_{4}x_{2})\,x_{5}^{-1}x_{1}x_{5}x_{4}\,(x_{5}x_{4}x_{2})^{-1},$$

$$\displaystyle t_{u}t_{v}(w)=(x_{5}x_{4}x_{3}x_{2})\,x_{1}x_{5}x_{3}\,(x_{5}x_{4}x_{3}x_{2})^{-1}.$$

Figure 5. The curves $t_{v}(z)$ and $t_{u}t_{v}(w)$ of Lemma 4.1.

Applying the formulas for $g$ and reducing,

$$\displaystyle g(d) \displaystyle=g(x_{3})\,g(x_{1})=(x_{4}x_{2}x_{4}^{-1})(x_{4})=x_{4}x_{2}=d^{\prime},$$

$$\displaystyle g(\alpha) \displaystyle=(x_{4}x_{1}x_{4}^{-1})(x_{4})=x_{4}x_{1}\sim x_{1}x_{4}=\alpha^{\prime},$$

$$\displaystyle g(\beta) \displaystyle=x_{4}x_{3}^{-1}x_{4}^{-1}x_{5}x_{4}x_{3}\,x_{2}x_{4}^{-1}\sim x_{3}^{-1}x_{4}^{-1}x_{5}x_{4}x_{3}x_{2}\sim\beta^{\prime},$$

$$\displaystyle g(u) \displaystyle=x_{4}x_{2}x_{1}x_{4}^{-1}\sim x_{2}x_{1}=V_{1},$$

$$\displaystyle g(v) \displaystyle=x_{5}x_{4}x_{3}x_{1}x_{4}^{-1}=V_{3},$$

$$\displaystyle g\bigl(t_{v}(z)\bigr) \displaystyle=x_{4}x_{3}^{-1}\,x_{5}x_{4}\,x_{3}x_{4}^{-1}\sim x_{5}x_{4}=V_{2},$$

$$\displaystyle g\bigl(t_{u}t_{v}(w)\bigr) \displaystyle=(x_{4})(x_{4}x_{3}x_{4}^{-1})(x_{4}x_{2}x_{4}^{-1})=x_{4}\,x_{4}x_{3}x_{2}\,x_{4}^{-1}\sim V_{0},$$

where $\sim$ denotes conjugacy. The permutation of the holes is read off from the images of $x_{1},\dots,x_{5}$, each a conjugate of a generator, and $g$ is the identity near $\delta_{0}$ since its support can be chosen away from it. ∎

###### Proposition 4.2.

Three Hurwitz moves transform Baykur’s factorization into

$$B=t_{u}t_{v}t_{w}t_{z}=t_{t_{u}t_{v}(w)}\;t_{u}\;t_{t_{v}(z)}\;t_{v},$$

and the diffeomorphism $g$ of Lemma 4.1 carries the four curves on the right to the curves $V_{0},V_{1},V_{2},V_{3}$ of Fig. 2. In particular $gBg^{-1}=B^{\prime}$ and $(Y_{B},\xi_{B})\cong(ST^{*}K,\xi_{\mathrm{can}})$.

###### Proof.

The identity (4) is obtained from $t_{u}t_{v}t_{w}t_{z}$ by the elementary moves $t_{a}t_{b}=t_{t_{a}(b)}t_{a}$, applied to the second, third and first pairs of factors in turn:

$$(u,v,w,z)\to\bigl(u,t_{v}(w),v,z\bigr)\to\bigl(u,t_{v}(w),t_{v}(z),v\bigr)\to\bigl(t_{u}t_{v}(w),u,t_{v}(z),v\bigr).$$

Since $g\,t_{c}\,g^{-1}=t_{g(c)}$ for every simple closed curve $c$, Lemma 4.1 gives

$$gBg^{-1}=t_{g(t_{u}t_{v}(w))}\,t_{g(u)}\,t_{g(t_{v}(z))}\,t_{g(v)}=t_{V_{0}}t_{V_{1}}t_{V_{2}}t_{V_{3}}=B^{\prime}.$$

Conjugate monodromies give isomorphic open books [5, §2]: the conjugating diffeomorphism need only preserve the orientation of the page and map $\partial\Sigma_{0}^{6}$ to itself. Here, for a representative of $B$, denoted by the same letter, the map $(x,t)\mapsto(g(x),t)$ from the mapping torus of $B$ to that of $gBg^{-1}$, which represents $B^{\prime}$, extended by $g|_{\partial\Sigma_{0}^{6}}\times\mathrm{id}$ on $\partial\Sigma_{0}^{6}\times D^{2}$, is an isomorphism of open books $(\Sigma_{0}^{6},B)\to(\Sigma_{0}^{6},B^{\prime})$ which permutes the binding components. Hence $(Y_{B},\xi_{B})$ is contactomorphic to the contact manifold supported by $(\Sigma_{0}^{6},B^{\prime})$, which is $(ST^{*}K,\xi_{\mathrm{can}})$ by [17, Theorem 3.7]. ∎

###### Remark 4.3.

Proposition 2.3 is Baykur’s generalized lantern relation $Bt_{\alpha}t_{\beta}=\Delta$, with $\Delta=t_{\delta_{0}}t_{\delta_{1}}^{2}t_{\delta_{2}}^{2}t_{\delta_{3}}^{2}t_{\delta_{4}}^{2}t_{\delta_{5}}$ [3, Lemma 3], transported by $g$. Indeed, by Lemma 4.1, $g(\alpha)=\alpha^{\prime}$ and $g(\beta)=\beta^{\prime}$, and $g$ carries $\delta_{5}$, the hole with exponent one in $\Delta$, to $\delta_{3}$, so $g\Delta g^{-1}=\Delta^{\prime}$. Together with Proposition 4.2 this gives $B^{\prime}t_{\alpha^{\prime}}t_{\beta^{\prime}}=g(Bt_{\alpha}t_{\beta})g^{-1}=g\Delta g^{-1}=\Delta^{\prime}$.

###### Remark 4.4.

The diffeomorphism $g$ and the Hurwitz moves were found by a computer search in the action on $\pi_{1}(\Sigma_{0}^{6},\ast)$ of the group $\widehat{\Gamma}$ of [19, §4.1], which contains $g$. The verification above is by hand. In hindsight, $g$ is explained by Proposition 2.3, which is proved independently: any diffeomorphism carrying $(\alpha,\beta)$ to $(\alpha^{\prime},\beta^{\prime})$ and $\delta_{5}$ to $\delta_{3}$ conjugates $B=\Delta t_{\beta}^{-1}t_{\alpha}^{-1}$ to $\Delta^{\prime}t_{\beta^{\prime}}^{-1}t_{\alpha^{\prime}}^{-1}=B^{\prime}$.

###### Proof of Theorem 1.1(3).

By Proposition 4.2 and Lemma 4.1, the diffeomorphism $g$ satisfies $gBg^{-1}=B^{\prime}$, $g(d)=d^{\prime}$ and $g(\alpha)=\alpha^{\prime}$. Since $gt_{c}g^{-1}=t_{g(c)}$ for every simple closed curve $c$, conjugation by $g$ carries Baykur’s monodromy $t_{d}B$ to $t_{d^{\prime}}B^{\prime}$. As in the proof of Proposition 4.2, conjugate monodromies give isomorphic open books, so Baykur’s contact $3$–manifold is contactomorphic to the one supported by $(\Sigma_{0}^{6},t_{d^{\prime}}B^{\prime})$, which is $(Y,\xi)$.

For the fillings we compare ordered vanishing cycles. A Lefschetz fibration over the disk is determined up to diffeomorphism by its fiber and the isotopy classes of its ordered vanishing cycles, and Hurwitz moves do not change it up to diffeomorphism [10, §8.2]. Baykur’s filling $X^{\mathrm{B}}_{n}$ has the ordered vanishing cycles $d,\,t_{\alpha}^{n}(u),\,t_{\alpha}^{n}(v),\,t_{\alpha}^{n}(w),\,t_{\alpha}^{n}(z)$. Keeping $d$ fixed, we apply to the last four the three Hurwitz moves of Proposition 4.2, transported by $t_{\alpha}^{n}$, which gives $d,\,t_{\alpha}^{n}(t_{u}t_{v}(w)),\,t_{\alpha}^{n}(u),\,t_{\alpha}^{n}(t_{v}(z)),\,t_{\alpha}^{n}(v)$. Applying $g$ and using $gt_{\alpha}g^{-1}=t_{\alpha^{\prime}}$ and Lemma 4.1, this list becomes $d^{\prime},\,t_{\alpha^{\prime}}^{n}(V_{0}),\,t_{\alpha^{\prime}}^{n}(V_{1}),\,t_{\alpha^{\prime}}^{n}(V_{2}),\,t_{\alpha^{\prime}}^{n}(V_{3})$, which are the ordered vanishing cycles of the factorization $P^{\prime}_{n}=t_{d^{\prime}}\,t_{\alpha^{\prime}}^{n}B^{\prime}t_{\alpha^{\prime}}^{-n}$. Hence $X^{\mathrm{B}}_{n}$ is diffeomorphic to the Lefschetz fibration of $P^{\prime}_{n}$, which is diffeomorphic to $X_{n}$ by the proof of Theorem 1.1(2). ∎

###### Proof of Corollary 1.3.

As in the proof of Theorem 1.1(3), conjugation by $g$ carries the open book $(\Sigma_{0}^{6},t_{d_{m}}B)$ to $(\Sigma_{0}^{6},t_{g(d_{m})}B^{\prime})$. Moreover, the three Hurwitz moves of Proposition 4.2, transported by $t_{\alpha}^{n}$ and applied with $t_{d_{m}}$ held fixed, followed by $g$, carry the ordered vanishing cycles of the factorization $t_{d_{m}}t_{\alpha}^{n}Bt_{\alpha}^{-n}$, whose Lefschetz fibration is $X_{m,n}$, to those of $t_{g(d_{m})}t_{\alpha^{\prime}}^{n}B^{\prime}t_{\alpha^{\prime}}^{-n}$. By Proposition 3.2 with $c=g(d_{m})$, the contact $3$–manifold $(Y_{m},\xi_{m})$ is obtained from $(ST^{*}K,\xi_{\mathrm{can}})$ by Legendrian surgery along a page realization of $g(d_{m})$, and $X_{m,n}\cong DT^{*}K\cup h_{\psi^{-n}(g(d_{m}))}$. The same argument applies to $d^{\prime}_{m}$. By [19, Theorem 1.1] these fillings are rational homology balls, pairwise non-homeomorphic for fixed $m$, and $(ST^{*}K,\xi_{\mathrm{can}})$ has a unique minimal weak symplectic filling up to homeomorphism by [14, Corollary 1.2]. ∎

Corollary 1.3 also explains why these fillings are rational homology balls. The disk cotangent bundle $DT^{*}K$ has the rational homology of a circle, since $H_{1}(DT^{*}K;\mathbb{Z})\cong H_{1}(K;\mathbb{Z})\cong\mathbb{Z}\oplus\mathbb{Z}/2$ and $H_{2}(DT^{*}K;\mathbb{Z})=0$. Under the diffeomorphism induced by $g$, the attaching circle of $X_{m,n}$ corresponds to $t_{\alpha}^{-n}(d_{m})$, whose image in $\pi_{1}(K)=\langle r,b\mid brb^{-1}=r^{-1}\rangle$, under the identification of [19, §4.2], is $r^{-(4mn+1)}b^{2}$ [19, Lemma 5.2]. Its image in $H_{1}(DT^{*}K;\mathbb{Q})\cong\mathbb{Q}$, generated by the image of $b$, is $2\neq 0$, and for $d^{\prime}_{m}$ it is $-2$ [19, Lemma 5.2]. So the $2$–handle kills the rational first homology and creates no rational second homology.

## 5. A Stein diagram

The fillings $X_{n}$ of Theorem 1.1 are obtained from $DT^{*}K$ by attaching a single Weinstein $2$–handle. Figure 6 shows a Stein domain of the same shape, which is diffeomorphic to the filling $W_{0}$ of [19, Example 4.7] of $(Y,\xi)$. For $W_{0}$ we use Baykur’s description, which is equivalent to ours by Theorem 1.1(3).

Figure 6. A Stein structure on $W_{0}$. Removing the green knot gives Gompf’s Stein diagram of $DT^{*}K$.

The purple Legendrian knot, with $\mathrm{tb}=-3$, together with the two pairs of balls, is Gompf’s Stein diagram [9, 18] of $DT^{*}K$, which is deformation equivalent to $(DT^{*}K,\omega_{\mathrm{can}})$ by [1, Theorem 7.3]. The green curve is a Legendrian unknot with $\mathrm{tb}=-1$ and $\mathrm{rot}=0$, a meridian of the purple knot. After the purple handle is attached, it becomes a Legendrian knot in $ST^{*}K$ representing the belt circle of the $2$–handle of $DT^{*}K$, which is smoothly a circle fiber of $ST^{*}K\to K$, and attaching a Weinstein $2$–handle along it gives a Stein domain diffeomorphic to $W_{0}$ by [19, Proposition 4.8]. The generator of $H_{2}(W_{0};\mathbb{Z})\cong\mathbb{Z}$ is the $2$–handle along the green knot, which runs over no $1$–handle and has rotation number zero, so $c_{1}=0$ in $H^{2}(W_{0};\mathbb{Q})$. The same holds for the Stein structure of the Lefschetz fibration $W_{0}$, whose generator is represented by the difference of the $2$–handles along two parallel copies of $d$. Since $\chi(W_{0})=1$ and $\sigma(W_{0})=-1$, both induced contact structures on $Y$ have $d_{3}$–invariant $\frac{1}{4}(c_{1}^{2}-2\chi-3\sigma)=\frac{1}{4}$.

###### Conjecture 5.1.

The Stein domain of Fig. 6 is deformation equivalent to the Stein filling $W_{0}$ of [19, Example 4.7]. In particular, $(Y,\xi)$ is obtained from $(ST^{*}K,\xi_{\mathrm{can}})$ by Legendrian surgery along a Legendrian realization of a circle fiber of $ST^{*}K\to K$.

Similarly, a Legendrian realization of the Kirby diagram of $X_{0}$ on the left of [19, Figure 4], with one $1$–handle and a $2$–handle along a Legendrian trefoil with $\mathrm{tb}=-7$ and $\mathrm{rot}=0$, gives a Stein structure on $X_{0}$ with $c_{1}=0$ and $d_{3}=\frac{1}{4}$, as for the Lefschetz fibration of $t_{d^{\prime}}B^{\prime}$, and we expect the two Stein structures to be deformation equivalent.

## Appendix A Proofs of Proposition 2.3

We give two proofs of the relation (5) below, from which Proposition 2.3 follows at the end of this appendix. The first explains how the relation arises, and the second does not depend on it.

### A.1. First proof, via the line arrangement

Consider the five lines

$$L_{1}\colon y=2x,\quad L_{2}\colon y=x-1,\quad L_{3}\colon y=0,\quad L_{4}\colon y=1-x,\quad L_{5}\colon y=-2x$$

in $\mathbb{R}^{2}$, shown in Fig. 7. They meet in two triple points, $p_{1}=(1,0)\in L_{2}\cap L_{3}\cap L_{4}$ and $p_{4}=(0,0)\in L_{1}\cap L_{3}\cap L_{5}$, and four double points, $p_{2}=L_{1}\cap L_{4}$ and $p_{3}=L_{2}\cap L_{5}$ at $x=\frac{1}{3}$, and $p_{5}=L_{1}\cap L_{2}$ and $p_{6}=L_{4}\cap L_{5}$ at $x=-1$. The line $L_{3}$ contains two intersection points, and each of the other lines contains three.

Figure 7. The five lines of Proposition 2.3, with $y$ scaled by $\frac{1}{2}$. Each intersection point is labeled by the curve it contributes to the relation.

We recall where the relation comes from [11, 3]. Regard the $L_{i}$ as complex lines in $\mathbb{C}^{2}$, and consider the projection $(x,y)\mapsto x$. Over a point $x$ of the $x$–plane, the vertical line $\{x\}\times\mathbb{C}$ meets the arrangement in five points, one on each $L_{i}$. Removing small disks around these points and truncating at large $|y|$, the fiber becomes the disk with five holes, where the hole $\delta_{i}$ corresponds to $L_{i}$. Over the complement of the $x$–coordinates $x(p)$ of the intersection points, these fibers form a locally trivial family, so moving $x$ along a loop gives a mapping class of the fiber. Near an intersection point $p$, the points of the lines through $p$ come together, and the monodromy along a small loop around $x(p)$ is the Dehn twist along a curve enclosing the holes of these lines, up to twists along the boundaries of these holes, which depend on the framings [11, Lemmas 2.1 and 2.2]. A large loop around all the $x(p)$ rotates all five points once around each other, and its monodromy is a product of boundary twists. Comparing the two gives the relation, and capping off all holes but one shows that the exponent of $t_{\delta_{i}}$ is $k_{i}-1$, where $k_{i}$ is the number of intersection points on $L_{i}$. Since the lines are real, all the curves can be compared in one reference fiber by moving along the real axis of the $x$–plane, passing each $x(p)$ along a small half circle, as in the bottom of Fig. 8. Along the real axis the five points are real and ordered from top to bottom, and each half circle reverses the order of the points of the lines through $p$ by a half twist.

Figure 8. Top: the sweep in the proof of Proposition 2.3. The reference fiber $x=x_{0}$ (blue) meets $L_{1},\ldots,L_{5}$ in this order from top to bottom, and it is identified with the disk with holes $\delta_{1},\ldots,\delta_{5}$, shown on the right. Moving the vertical fiber from right to left, as indicated by the arrow, it passes $p_{1},\ldots,p_{6}$. The gray line is an intermediate fiber. Bottom: the $x$–plane, the image of the projection $(x,y)\mapsto x$, with the $x$–coordinates of the intersection points directly below them, where $x(p_{2,3})=x(p_{2})=x(p_{3})$ and $x(p_{5,6})=x(p_{5})=x(p_{6})$, the path from $x_{0}$ passing each of them along a small half circle, and a loop around all of them.

We follow the conventions of [3] for Hironaka’s line-arrangement relation [11, Theorem 1.2]. Choose a vertical fiber $x=x_{0}$ to the right of all the intersection points, as in Fig. 8. Its intersections with $L_{1},\ldots,L_{5}$, ordered from top to bottom, occur in the order $12345$, and we identify this fiber with the disk with holes $\delta_{1},\ldots,\delta_{5}$, where $\delta_{i}$ corresponds to $L_{i}$. Move the vertical fiber from right to left, so that it passes through $p_{1},\ldots,p_{6}$ in this order, where $p_{2},p_{3}$ and $p_{5},p_{6}$ are crossed simultaneously. These two pairs have the same $x$–coordinate. The projection $(x,y)\mapsto x+\varepsilon y$, for small $\varepsilon>0$, separates them, and since the lines through $p_{2}$ and $p_{3}$ are disjoint from each other, as are those through $p_{5}$ and $p_{6}$, the corresponding half twists and Dehn twists commute, so the order within each pair does not matter. Upon crossing $p_{k}$, the lines through $p_{k}$ form a consecutive block in the current vertical ordering, and that block is reversed. The entries in $(i,j)$ below refer to the current positions of the strands, not to the labels of the lines.

| point | curve | lines | order before | reversed block | order after |
|---|---|---|---|---|---|
| $p_{1}$ | $V_{0}$ | $L_{2},L_{3},L_{4}$ | $12345$ | $(2,4)$ | $14325$ |
| $p_{2}$ | $\alpha^{\prime}$ | $L_{1},L_{4}$ | $14325$ | $(1,2)$ | $41325$ |
| $p_{3}$ | $\beta^{\prime}$ | $L_{2},L_{5}$ | $41325$ | $(4,5)$ | $41352$ |
| $p_{4}$ | $V_{3}$ | $L_{1},L_{3},L_{5}$ | $41352$ | $(2,4)$ | $45312$ |
| $p_{5}$ | $V_{1}$ | $L_{1},L_{2}$ | $45312$ | $(4,5)$ | $45321$ |
| $p_{6}$ | $V_{2}$ | $L_{4},L_{5}$ | $45321$ | $(1,2)$ | $54321$ |

The blocks $(1,2)$, $(4,5)$ and $(2,4)$ are reversed by the half twists $\sigma_{1}$, $\sigma_{4}$ and $\tau=\sigma_{2}\sigma_{3}\sigma_{2}$, respectively. The point $p_{k}$ contributes the Dehn twist along the curve $c_{k}$ obtained from the round curve enclosing the holes in the positions of its block by applying the inverses of the half twists of $p_{1},\ldots,p_{k-1}$, the one of $p_{1}$ applied last. Hironaka’s relation [11, Theorem 1.2], in the conventions of [3], whose factors occur in the reverse order $p_{6},\ldots,p_{1}$, gives

$$t_{c_{6}}t_{c_{5}}t_{c_{4}}t_{c_{3}}t_{c_{2}}t_{c_{1}}=t_{\delta_{0}}\prod_{i}t_{\delta_{i}}^{\,k_{i}-1},$$

where $k_{i}$ is the number of intersection points on $L_{i}$. Here $k_{3}=2$ and $k_{i}=3$ for $i\neq 3$, so the right side is $\Delta^{\prime}$. By (2) and (3),

$$\displaystyle c_{1} \displaystyle=x_{4}x_{3}x_{2}=V_{0}, \displaystyle c_{2} \displaystyle=\tau^{-1}(x_{2}x_{1})=x_{4}x_{1}\sim\alpha^{\prime},$$

$$\displaystyle c_{3} \displaystyle=\tau^{-1}\sigma_{1}^{-1}(x_{5}x_{4})=x_{5}x_{4}x_{3}x_{2}x_{3}^{-1}x_{4}^{-1}\sim\beta^{\prime}, \displaystyle c_{4} \displaystyle=\tau^{-1}\sigma_{1}^{-1}\sigma_{4}^{-1}(x_{4}x_{3}x_{2})=x_{5}x_{4}x_{3}x_{1}x_{4}^{-1}=V_{3},$$

$$\displaystyle c_{5} \displaystyle=\tau^{-1}\sigma_{1}^{-1}\sigma_{4}^{-1}\tau^{-1}(x_{5}x_{4})\sim x_{2}x_{1}=V_{1}, \displaystyle c_{6} \displaystyle=\tau^{-1}\sigma_{1}^{-1}\sigma_{4}^{-1}\tau^{-1}\sigma_{4}^{-1}(x_{2}x_{1})=x_{5}x_{4}=V_{2}.$$

The intermediate curves of these computations are shown in Fig. 9.

Since $V_{1}$ and $V_{2}$ are disjoint, as are $\alpha^{\prime}$ and $\beta^{\prime}$, the relation becomes

$$t_{V_{1}}t_{V_{2}}t_{V_{3}}\,t_{\alpha^{\prime}}t_{\beta^{\prime}}\,t_{V_{0}}=t_{\delta_{0}}\,t_{\delta_{1}}^{2}t_{\delta_{2}}^{2}\,t_{\delta_{3}}\,t_{\delta_{4}}^{2}t_{\delta_{5}}^{2}.$$

Figure 9. The curves $c_{1},\ldots,c_{6}$ of the proof of Proposition 2.3, after each half twist.

Figure 9 shows the curves $c_{1},\ldots,c_{6}$ of the proof of Proposition 2.3. The curve $c_{1}=V_{0}$ is round, and $c_{2},\ldots,c_{6}$ are obtained from round curves by applying the half twists one at a time, starting with the rightmost, using (3). Each arrow is labeled by the half twists applied since the previous picture, and pictures in which the curve does not change are omitted. The last picture in each row is the corresponding curve of Fig. 2.

### A.2. Second proof, via the action on the fundamental group

We prove (5) directly, for the six curves found above. This proof uses neither Hironaka’s theorem nor the conventions of the sweep, such as the direction of the half circles or the framings of the inner boundary components. Let $L$ denote the left side of (5).

First, each of the six Dehn twists is a round twist or the conjugate of a round twist by an explicit braid. The curves $V_{0}$, $V_{1}$ and $V_{2}$ are round. By (2), $\sigma_{1}\sigma_{4}(x_{4}x_{3}x_{2})=x_{4}^{-1}x_{5}x_{4}x_{3}x_{1}$, which is conjugate to $V_{3}=x_{5}x_{4}x_{3}x_{1}x_{4}^{-1}$, so $V_{3}=\eta(V_{0})$ with $\eta=\sigma_{1}\sigma_{4}$. By definition $\alpha^{\prime}=\sigma_{1}\sigma_{2}(\beta)$, where $\beta$ is round. By the computation of $c_{3}$ above, $\beta^{\prime}=\tau^{-1}\sigma_{1}^{-1}(V_{2})=\tau^{-1}(V_{2})$, where $\tau=\sigma_{2}\sigma_{3}\sigma_{2}$ is the half twist reversing $\delta_{2},\delta_{3},\delta_{4}$, since $\sigma_{1}^{-1}$ fixes $x_{5}x_{4}$. Hence

$$t_{V_{3}}=\eta\,t_{V_{0}}\,\eta^{-1},\qquad t_{\alpha^{\prime}}=\sigma_{1}\sigma_{2}\,t_{\beta}\,(\sigma_{1}\sigma_{2})^{-1},\qquad t_{\beta^{\prime}}=\tau^{-1}\,t_{V_{2}}\,\tau.$$

Second, we compute the action of $L$ on $\pi_{1}(\Sigma_{0}^{6},\ast)$. A right-handed Dehn twist along a round curve enclosing $\delta_{i},\ldots,\delta_{j}$ conjugates each of $x_{i},\ldots,x_{j}$ by $x_{j}\cdots x_{i}$ and fixes the other generators (Section 2), and the half twists act by (2) and (3). Applying $t_{V_{0}}$, $t_{\beta^{\prime}}$, $t_{\alpha^{\prime}}$, $t_{V_{3}}$, $t_{V_{2}}$ and $t_{V_{1}}$ in turn, we find that $L$ conjugates each of $x_{1},\ldots,x_{5}$ by $x_{5}x_{4}x_{3}x_{2}x_{1}$. The intermediate images are listed at the end of this appendix. The curve parallel to $\delta_{0}$ is the round curve enclosing $\delta_{1},\ldots,\delta_{5}$, so $t_{\delta_{0}}$ acts in the same way. Hence $Lt_{\delta_{0}}^{-1}$ acts trivially on $\pi_{1}(\Sigma_{0}^{6},\ast)$.

Third, a mapping class $f$ of $\Sigma_{0}^{6}$ that acts trivially on $\pi_{1}(\Sigma_{0}^{6},\ast)$ is a product of twists along $\delta_{1},\ldots,\delta_{5}$. Indeed, capping each inner boundary component by a disk with one marked point gives a homomorphism from the mapping class group of $\Sigma_{0}^{6}$ to that of the disk with five marked points, whose kernel is the free abelian group generated by $t_{\delta_{1}},\ldots,t_{\delta_{5}}$ [6]. The image of $f$ acts trivially on the fundamental group of the disk minus the marked points, which is again the free group on $x_{1},\ldots,x_{5}$, so it is trivial by Artin’s theorem that this action is faithful [6]. Hence $f$ lies in the kernel. Applied to $f=Lt_{\delta_{0}}^{-1}$, this gives

$$L=t_{\delta_{0}}\,t_{\delta_{1}}^{e_{1}}t_{\delta_{2}}^{e_{2}}t_{\delta_{3}}^{e_{3}}t_{\delta_{4}}^{e_{4}}t_{\delta_{5}}^{e_{5}}$$

for some integers $e_{1},\ldots,e_{5}$.

Finally, we determine the exponents. Fix $i$, and cap off every inner boundary component other than $\delta_{i}$ by a disk. This gives an annulus with boundary $\delta_{0}\cup\delta_{i}$, whose mapping class group is infinite cyclic, generated by the twist $t$ along its core. Under capping, $t_{\delta_{0}}$ and $t_{\delta_{i}}$ both map to $t$, and $t_{\delta_{j}}$ for $j\neq i$ maps to the identity. A curve enclosing $\delta_{i}$ becomes parallel to the core, so its twist maps to $t$, and a curve not enclosing $\delta_{i}$ bounds a disk, so its twist maps to the identity. The six curves enclose the holes

$$V_{1}\colon\{\delta_{1},\delta_{2}\},\quad V_{2}\colon\{\delta_{4},\delta_{5}\},\quad V_{3}\colon\{\delta_{1},\delta_{3},\delta_{5}\},\quad\alpha^{\prime}\colon\{\delta_{1},\delta_{4}\},\quad\beta^{\prime}\colon\{\delta_{2},\delta_{5}\},\quad V_{0}\colon\{\delta_{2},\delta_{3},\delta_{4}\},$$

so $\delta_{i}$ is enclosed by exactly $k_{i}$ of them, namely three for $i\neq 3$ and two for $i=3$. Hence $L$ maps to $t^{k_{i}}$, and the right side maps to $t^{1+e_{i}}$. This gives $e_{i}=k_{i}-1$, that is, $(e_{1},\ldots,e_{5})=(2,2,1,2,2)$, and (5) holds.

We list the action on $\pi_{1}(\Sigma_{0}^{6},\ast)$ used in the second step. We apply $t_{V_{0}}$, $t_{\beta^{\prime}}$, $t_{\alpha^{\prime}}$, $t_{V_{3}}$, $t_{V_{2}}$ and $t_{V_{1}}$ in turn, where $t_{V_{3}}=\eta\,t_{V_{0}}\eta^{-1}$ with $\eta=\sigma_{1}\sigma_{4}$, $t_{\alpha^{\prime}}=\sigma_{1}\sigma_{2}\,t_{\beta}\,(\sigma_{1}\sigma_{2})^{-1}$ and $t_{\beta^{\prime}}=\tau^{-1}t_{V_{2}}\tau$, and each round twist acts as described in Section 2. After each step, the image of $x_{j}$ is $c_{j}x_{j}c_{j}^{-1}$ for a word $c_{j}$, and we list these words, after free reduction.

- After $t_{V_{0}}$: $c_{1}=1$, $c_{2}=x_{4}x_{3}$, $c_{3}=c_{4}=x_{4}x_{3}x_{2}$, $c_{5}=1$.

- After $t_{\beta^{\prime}}$: $c_{1}=1$, $c_{2}=x_{5}x_{4}x_{3}$, $c_{3}=x_{5}x_{4}x_{3}x_{2}x_{3}^{-1}x_{4}^{-1}x_{5}^{-1}x_{4}$, $c_{4}=x_{5}x_{4}x_{3}x_{2}x_{3}^{-1}x_{4}^{-1}x_{5}^{-1}x_{4}x_{3}$, $c_{5}=x_{5}x_{4}x_{3}x_{2}x_{3}^{-1}x_{4}^{-1}$.

- After $t_{\alpha^{\prime}}$: $c_{1}=x_{4}$, $c_{2}=x_{5}x_{4}x_{3}$, $c_{3}=x_{5}x_{4}x_{3}x_{2}x_{3}^{-1}x_{4}^{-1}x_{5}^{-1}x_{4}$, $c_{4}=x_{5}x_{4}x_{3}x_{2}x_{3}^{-1}x_{4}^{-1}x_{5}^{-1}x_{4}x_{3}x_{1}$, $c_{5}=x_{5}x_{4}x_{3}x_{2}x_{3}^{-1}x_{4}^{-1}$.

- After $t_{V_{3}}$: $c_{1}=c_{2}=x_{5}x_{4}x_{3}$, $c_{3}=x_{5}x_{4}x_{3}x_{2}x_{1}$, $c_{4}=x_{5}x_{4}x_{3}x_{2}x_{1}x_{4}^{-1}x_{5}^{-1}$, $c_{5}=x_{5}x_{4}x_{3}x_{2}x_{1}x_{4}^{-1}$.

- After $t_{V_{2}}$: $c_{1}=c_{2}=x_{5}x_{4}x_{3}$, $c_{3}=c_{4}=c_{5}=x_{5}x_{4}x_{3}x_{2}x_{1}$.

- After $t_{V_{1}}$: $c_{1}=x_{5}x_{4}x_{3}x_{2}$, $c_{2}=c_{3}=c_{4}=c_{5}=x_{5}x_{4}x_{3}x_{2}x_{1}$.

In the last line, $c_{1}=x_{5}x_{4}x_{3}x_{2}$ may be replaced by $x_{5}x_{4}x_{3}x_{2}x_{1}$, since $x_{1}$ commutes with itself. So the last line is conjugation by $x_{5}x_{4}x_{3}x_{2}x_{1}$, which is the action of $t_{\delta_{0}}$.

In either case, since the right side of (5) is a product of boundary twists, it is central, and conjugating by $t_{V_{0}}$ gives

$$t_{V_{0}}t_{V_{1}}t_{V_{2}}t_{V_{3}}\,t_{\alpha^{\prime}}t_{\beta^{\prime}}=t_{\delta_{0}}\,t_{\delta_{1}}^{2}t_{\delta_{2}}^{2}\,t_{\delta_{3}}\,t_{\delta_{4}}^{2}t_{\delta_{5}}^{2},$$

that is, $B^{\prime}t_{\alpha^{\prime}}t_{\beta^{\prime}}=\Delta^{\prime}$.
