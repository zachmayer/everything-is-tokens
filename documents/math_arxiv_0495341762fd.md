---
url: https://arxiv.org/abs/2611.28247v1
published: 2026-11-20T19:26:30+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# A Note on the Topos-Inadmissibility of Free Heyting Algebras

Yiqi Xu and Linguan Ye have recently settled the long-standing open question about which Heyting algebras are *topos-admissible*, that is, occur as the truth values of some topos. They prove that free Heyting algebras with two or more generators are not topos admissible. Their proof has been simplified by Zoltan Kocsis and by Sam van Gool. Here I make some further simplifications, emphasising algebraic methods over Kripke semantics and in particular the use of Sierpiński cones of Heyting algebras.

## 1 Introduction

If $\mathscr{E}$ is a (locally small) topos [11], then its subobject classifier $\Omega_{\mathscr{E}}$ is a Heyting algebra object in $\mathscr{E}$ and hence the set of its truth values $1\rightarrow\Omega_{\mathscr{E}}$ (in bijection with the subobjects of the terminal object $1$ in $\mathscr{E}$) is a Heyting algebra in the category of sets and functions. Following Abbadini et al. [1], call a Heyting algebra *topos-admissible* if it is isomorphic to one of this form and *topos-inadmissible* if it is not. Complete Heyting algebras are topos-admissible via toposes of sheaves; Boolean algebras are topos-admissible [10, Exercise 9.11]; and recently Abbadini et al. [1] have shown, more generally, that all étale-finite Heyting algebras are topos-admissible. The question of whether *all* Heyting algebras are in fact topos-admissible is probably as old as Lawvere and Tierney’s notion of elementary topos (1969–70). I had my attention drawn to the question by a seminar on Heyting algebras given by Freyd while he was visiting Cambridge in October 1980.

Xu and Ye [29] have settled in the negative this long-standing question, by proving that *the free Heyting algebra on two generators is topos-inadmissible*. Write $\mathbf{H}(X)$ for the free Heyting algebra on a set $X$ of generators. In broad terms, Xu and Ye’s proof strategy is to demonstrate that $\mathbf{H}(2)$ fails to have certain completeness properties that it would have to have were it topos-admissible. Ironically this is no different from the strategy I adopted in the 1980s when trying to show that $\mathbf{H}(\omega)$ is topos-inadmissible by proving that the inclusion $\mathbf{H}(\omega)\rightarrowtail\mathbf{H}(\omega+1)$ does not have left and right adjoints (it is not too hard to see that such adjoints would have to exist were $\mathbf{H}(\omega)$ to be topos-admissible). Contrary to expectations, those adjoints do exist [21]. Although that means this particular completeness property does not serve the purpose, the consolation prize was an interesting new property of intuitionistic and other logics, uniform interpolation [27].

During the early part of this century the expectation was that the question about topos admissibility has a positive answer. The reason for this was an incomplete preprint by the late Dimitri Pataraia [19] that circulated among interested parties. Its abstract claims to resolve the question via the notion of “higher order cylindric Heyting algebra” (*hocha*). This gives a cylindric algebra treatment of intuitionistic higher-order logic, in contrast to the treatment in terms of triposes [9, 22] founded upon Lawvere’s category-theoretic notion of hyperdoctrine [15]. Hochas correspond to minimal toposes [12] and in particular, given a hocha one can construct a corresponding topos whose Heyting algebra of truth values is isomorphic to the one given by the hocha. Thus it remains to construct a hocha with a given Heyting algebra of truth-values. Pataraia [private communication] intended to do this via the particular construction of free Heyting algebras due to Ghilardi [8], but the details are missing from [19] and now we know that this approach cannot work in general.

In 2025 the talk [20] encouraged renewed attention to this question of topos admissibility, resulting in work such as [1] and culminating in the negative solution by Xu and Ye [29]. Their proof of topos-inadmissibility of $\mathbf{H}(2)$ makes use of Bellissima’s construction of finitely generated free Heyting algebras using Kripke models [4, 5] [30, Remark 4.17]. The proof has been simplified by Kocsis [13] and by van Gool [26], also using Kripke semantics. In particular Kocsis shows that an incompleteness property of $\mathbf{H}(2)$ that does serve the purpose has to do with the following subset of a Heyting algebra $H$ equipped with a distinguished element $a$:

$$\nabla(H,a)\triangleq\{h\vee(h\mathbin{\shortrightarrow}a)\mid h\in H\}$$

Kocsis [13] cites as motivation for considering $\nabla(H,a)$ the work of Simmons [24] on a localic version of the Cantor–Bendixson coderivative and the recent work of Férée and Shilito [6] on uniform interpolation for the KM modal logic. When $H=\mathbf{H}(2)$ and $a$ is one of the two generators, one can show that (a) *$\nabla(H,a)$ would have to have an infimum were $\mathbf{H}(2)$ to be topos-admissible*, but that (b) *it does not have an infimum*. Here I give proofs of (a) and (b) emphasising algebraic methods over Kripke semantics and in particular the use of Sierpiński cones of Heyting algebras.

## 2 Preliminaries on Heyting Algebras

In this note $\mathbf{Heyt}$ is the category of Heyting algebras and their morphisms [3, Chapter IX]. The partial order, top, binary meet, bottom, binary join, Heyting implication and Heyting bi-implication operations of a Heyting algebra are denoted by $\leq$, $\top$, $\wedge$, $\bot$, $\vee$, $\mathbin{\shortrightarrow}$ and $\mathbin{\leftrightarrow}$ respectively. I write $h<k$ to mean $h\leq k\mathrel{\&}h\not=k$. Meets and joins of subsets $S$ of a Heyting algebra are denoted by ${\wedge}S$ and ${\vee}S$ when they exist—for example, when $S$ is finite, or when the Heyting algebra is complete.

### 2.1 Free Heyting algebras

Let $\mathbf{H}(X)$ denote the *free Heyting algebra* on a set $X$. It comes equipped with a function

$$\eta_{X}:X\rightarrow\mathbf{H}(X)$$

that together are determined up to isomorphism by the universal property that for all functions $f:X\rightarrow H$ from $X$ to a Heyting algebra $H$, there is a unique morphism of Heyting algebras $\bar{f}:\mathbf{H}(X)\rightarrow H$ with $\bar{f}\circ\eta_{X}=f$. Since there is an injection from $X$ to some Heyting algebra (for example the powerset of $X$ ordered by inclusion), $\eta_{X}$ is an injection. Sometimes I identify $X$ with its image under $\eta_{X}$ and just write $x\in\mathbf{H}(X)$ when $x\in X$.

Recall that the initial Heyting algebra $\mathbf{H}(\emptyset)$ is the two-element algebra $2=\{\bot<\top\}$ and that the free Heyting algebra on one generator $\mathbf{H}(1)$ is the Rieger–Nishimura lattice [23, 18], which is an infinite, but complete Heyting algebra.

### 2.2 Terms

Free Heyting algebras can be presented as quotients of the set $\Sigma(X)$ of algebraic terms over a set $X$ of generators for a signature $\Sigma$, for a number of different choices of signature $\Sigma$. It is convenient (at least for the proof of Proposition 6 in the Appendix) to use a signature with operations for all finite meets and joins rather than just for nullary and binary ones. So inductively define $\Sigma(X)$ as follows:

- each $x\in X$ is in $\Sigma(X)$

- for each finite subset $S\subseteq\Sigma(X)$ we have a conjunction term ${\wedge}S$ and a disjunction term ${\vee}S$ in $\Sigma(X)$

- for each $\varphi$ and $\psi$ in $\Sigma(X)$ there is an implication term $\varphi\mathbin{\shortrightarrow}\psi$ in $\Sigma(X)$.

Then $\mathbf{H}(X)$ is the quotient of $\Sigma(X)$ by the equivalence relation associated with the usual pre-order on $\Sigma(X)$ for intuitionistic entailment, here just denoted by $\leq_{X}$. Write $[\varphi]_{X}\in\mathbf{H}(X)$ for the equivalence class of $\varphi\in\Sigma(X)$. Abbreviate $\leq_{X}$ and $[\varphi]_{X}$ by $\leq$ and $[\varphi]$ in case $X$ is clear from the context.

The operations on $\Sigma(X)$ for falsity ($\bot$), binary disjunction ($\varphi\vee\psi$), truth ($\top$), binary conjunction ($\varphi\wedge\psi$) and intuitionistic bi-implication ($\varphi\mathbin{\leftrightarrow}\psi$) are treated as abbreviations: $\bot\triangleq{\vee}\emptyset$, $\varphi\vee\psi\triangleq{\vee}\{\varphi,\psi\}$, $\top\triangleq{\wedge}\emptyset$, $\varphi\wedge\psi\triangleq{\wedge}\{\varphi,\psi\}$, $\varphi\mathbin{\leftrightarrow}\psi\triangleq{\wedge}\{\varphi\mathbin{\shortrightarrow}\psi,\psi\mathbin{\shortrightarrow}\varphi\}$.

The following property goes back to McKinsey and Tarski [16], McKinsey and Tarski [17].

###### Proposition 1 (Finite model property).

For each free Heyting algebra $H$, the collection of surjective morphisms $H\twoheadrightarrow K$ in $\mathbf{Heyt}$ with $K$ finite, is jointly monic.

###### Proof.

Suppose $H=\mathbf{H}(X)$ for some set $X$. It suffices to construct for each $\varphi\in\Sigma(X)$ a surjective morphism $f_{\varphi}:\mathbf{H}(X)\rightarrow K_{\varphi}$ to a finite Heyting algebra with the property that ${f_{\varphi}[\varphi]=\top}\Rightarrow{[\varphi]=\top}$.

Given $\varphi\in\Sigma(X)$, let $K_{\varphi}\subseteq\mathbf{H}(X)$ be the sublattice generated by the finitely many elements of the form $[\psi]$ where $\psi$ is a sub-term of the term $\varphi$ (write $\psi\in\varphi$ to indicate this). Since finitely generated distributive lattices are finite, $K_{\varphi}$ is finite and hence is a complete Heyting algebra (although not necessarily a sub-Heyting algebra of $\mathbf{H}(X)$). Let $f_{\varphi}:\mathbf{H}(X)\rightarrow K_{\varphi}$ be the Heyting algebra morphism induced by the function $X\rightarrow K_{\varphi}$ that maps $x\in X$ to $[x]$ if $x$ occurs in $\varphi$ and to $\bot$ otherwise. It suffices to prove

$$\forall\psi\in\varphi.\;f_{\varphi}[\psi]=[\psi]$$

since from (2) we have that $f_{\varphi}$ is a surjection and ${f_{\varphi}[\varphi]=\top}\Rightarrow{[\varphi]=\top}$, as required. The proof of (2) is by induction on the structure of $\psi$. The case when $\psi$ is $x\in X$ holds by definition of $f_{\varphi}$. The cases for finite meets and joins are immediate, because $K_{\varphi}$ is a sublattice of $\mathbf{H}(X)$ and $f_{\varphi}$ preserves those operations. Finally, in case $(\psi\mathbin{\shortrightarrow}\theta)\in\varphi$, then $f_{\varphi}$ sends $[\psi\mathbin{\shortrightarrow}\theta]$ to the Heyting implication of $[\psi]$ and $[\theta]$ in $K_{\varphi}$, that is, to the greatest $h\in K_{\varphi}$ with $h\wedge[\psi]\leq[\theta]$ in $\mathbf{H}(X)$; and since $\psi\mathbin{\shortrightarrow}\theta\in\varphi$, that greatest $h$ is $[\psi\mathbin{\shortrightarrow}\theta]$. ∎

### 2.3 Finitely presented Heyting algebras

Recall that quotients of a Heyting algebra $H$ correspond to *filters*, that is, subsets $F\subseteq H$ that are closed upwards and closed under finite meets. Given such a filter, the corresponding congruence on $H$ identifies $h$ and $k$ just when $h\mathbin{\leftrightarrow}k\in F$. Write $H/F$ for the quotient Heyting algebra and $h/F$ for the equivalence class of $h\in H$ in $H/F$. Given a morphism $f:H\rightarrow K$ in $\mathbf{Heyt}$, its *kernel* is the filter

$$\ker f\triangleq\{h\in H\mid f(h)=\top\}$$

and $f$ has an epi-mono factorization as $H\twoheadrightarrow H/\ker f\rightarrowtail K$.

Finitely generated filters $F$ are *principal*, that is of the form ${\uparrow_{H}}(h)\triangleq\{k\in H\mid h\leq k\}$ for some $h$ (since if $F$ is generated by a finite subset $S$, we can take $h={\wedge}S$). In this case we write $H/F$ just as $H/h$ and write the equivalence class $k/F$ just as $k/h$. The quotient $H\twoheadrightarrow H/h$ is isomorphic to the morphism

$$q_{h}:H\rightarrow{\downarrow}_{H}(h)$$

where ${\downarrow}_{H}(h)\triangleq\{h^{\prime}\in H\mid h^{\prime}\leq h\}$ and $q_{h}$ maps each $h^{\prime}\in H$ to $h^{\prime}\wedge h$.

Like any category of algebras for a finitary algebraic theory, $\mathbf{Heyt}$ is a locally finitely presentable category [7]. The finitely presented objects are quotients of free objects by finitely generated congruences; and a congruence generated by equations $h_{1}=k_{1},\ldots,h_{n}=k_{n}$ corresponds to the principal filter ${\uparrow}({\wedge}\{h_{i}\mathbin{\leftrightarrow}k_{i}\mid i=1,\ldots,n\}$). Thus we have that *finitely presented Heyting algebras* are the ones isomorphic to $\mathbf{H}(X)/h$ for some finite set $X$ and some $h\in\mathbf{H}(X)$.

### 2.4 Residual finiteness

Given a Heyting algebra $H$, say that $c\in H$ *has finite height* in $H$ if ${\downarrow}_{H}(c)$ is a finite set. Write $\mathrm{Fin}(H)$ for the subset of all such $c$.

###### Proposition 2.

If $f:H\rightarrow K$ is a morphism in $\mathbf{Heyt}$ from a finitely presented Heyting algebra to a finite one, then $\ker f$ is a principal filter ${\uparrow_{H}}(h)$ for some $h\in\mathrm{Fin}(H)$.

###### Proof.

We can assume that $f$ is a surjection, since otherwise we can replace $K$ by the image of $f$. If $\ker f$ is principal, say $\ker f={\uparrow_{H}}(h)$, then (as remarked in section 2.3) ${\downarrow}_{H}(h)$ is isomorphic to the finite Heyting algebra $K$; hence $h$ has finite height. So we just have to show that $\ker f$ is a principal filter. We can also assume $H$ is a finitely generated free algebra, that is, $H=\mathbf{H}(X)$ for some finite set $X$; because given a surjective morphism $q:\mathbf{H}(X)\twoheadrightarrow H$, if $\ker(f\circ q)={\uparrow}_{\mathbf{H}(X)}(k)$ then $\ker(f)={\uparrow}_{H}(q(k))$.

Given that $f$ is a surjective function $\mathbf{H}(X)\twoheadrightarrow K$, for each $k$ in the finite set $K$ we can find some $\varphi_{k}\in\Sigma(X)$ with $f[\varphi_{k}]=k$. Consider the following finite collection of algebraic terms in $\Sigma(X)$:

$$x\mathbin{\leftrightarrow}\varphi_{f[x]}\qquad\varphi_{{\wedge}F}\mathbin{\leftrightarrow}{\wedge}\{\varphi_{k}\mid k\in F\}\qquad\varphi_{{\vee}F}\mathbin{\leftrightarrow}{\vee}\{\varphi_{k}\mid k\in F\}\qquad\varphi_{k\mathbin{\shortrightarrow}k^{\prime}}\mathbin{\leftrightarrow}\varphi_{k}\mathbin{\shortrightarrow}\varphi_{k^{\prime}}$$

where $x$ ranges over the finite set $X$, $F$ ranges over finite subsets of $K$, and $k$ and $k^{\prime}$ range over $K$. Let $\varphi_{f}\in\Sigma(X)$ be the conjunction term for this finite set of terms. Since $f$ is a morphism of Heyting algebras, by construction of $\varphi_{f}$ we have $f[\varphi_{f}]=\top$, so that ${\uparrow_{H}}[\varphi_{f}]\subseteq\ker f$. Furthermore, one can prove by induction on the structure of the term $\psi\in\Sigma(X)$ that

$$\forall\psi\in\Sigma(X).\;\varphi_{f}\leq(\varphi_{f[\psi]}\mathbin{\leftrightarrow}\psi)$$

Hence if $[\psi]\in\ker f$ then $\varphi_{f[\psi]}=\varphi_{\top}$, so $\varphi_{f}\leq\varphi_{\top}\mathbin{\leftrightarrow}\psi$ and hence that $\varphi_{f}\leq\psi$ (because $\varphi_{f}\leq\varphi_{\top}$ by construction). Therefore altogether we have that $\ker f={\uparrow_{H}}[\varphi_{f}]$ is a principal filter. ∎

In view of the above proposition the usual notion of residual finiteness from universal algebra becomes for Heyting algebras the following:

###### Definition 3.

A Heyting algebra $H$ is *residually finite* if for all $h,k\in H$

$$(\forall c\in\mathrm{Fin}(H).\;h\wedge c\leq k\wedge c)\Rightarrow{h\leq k}$$

or equivalently, if the morphism

$$\displaystyle H \displaystyle\rightarrow\textstyle\prod_{c\in\mathrm{Fin}(H)}{\downarrow}_{H}(c)$$

$$\displaystyle h \displaystyle\mapsto(h\wedge c\mid c\in\mathrm{Fin}(H))$$

is injective, or equivalently, if $\top$ is the join of $\mathrm{Fin}(H)$ in $H$.

###### Proposition 4.

Every finitely presented Heyting algebra is residually finite.

###### Proof.

Note that if $H$ is residually finite, then for any $h\in H$

$$h=h\wedge\top=h\wedge{\vee}\mathrm{Fin}(H)={\vee}\{h\wedge c\mid c\in\mathrm{Fin}(H)\}={\vee}\{c\in\mathrm{Fin}(H)\mid c\leq h\}={\vee}\mathrm{Fin}({\downarrow}_{H}(h))$$

so that ${\downarrow}_{H}(h)\cong H/h$ is also residually finite. So it suffices to prove the proposition when $H=\mathbf{H}(X)$ with $X$ finite. In that case, that (5) is injective follows by combining Propositions 1 and 2. ∎

###### Corollary 5.

A finitely presented Heyting algebra that is infinite has infinitely many elements of finite height.

###### Proof.

If $H$ is finitely presented then by Proposition 4, it is residually finite. So if $\mathrm{Fin}(H)$ is finite, then the codomain of the injective function (5) is a finite product of finite Heyting algebras and hence its domain is also finite. ∎

### 2.5 Coprimes

Given a Heyting algebra $H$, an element $c\in H$ is *coprime* if for all finite $S\subseteq H$ it is the case that $c\leq{\vee}S\Rightarrow\exists h\in S.\;c\leq h$ (so that in particular $c\not=\bot$). We need the following fact about free Heyting algebras.

###### Proposition 6.

In a free Heyting algebra, every element is a finite join of coprime elements.

###### Proof.

For finitely generated free Heyting algebras, this is an immediate consequence of [25, Theorem 3]. I prefer a proof using Sierpiński cones (defined in the next section) that works for arbitrary free Heyting algebras and that I learned from Peter Freyd in 1980. It is given in Appendix A. ∎

### 2.6 Sierpiński cone

The *Sierpiński cone* $\mathop{\mathbf{scn}}H$ of a Heyting algebra $H$ (sometimes called the *Freyd cover*, or the *scone* of $H$) is obtained as a poset by adjoining a new greatest element ($\top$) to $H$. Write $(\_)^{-}:H\rightarrow\mathop{\mathbf{scn}}H$ for the order embedding of $H$ into $\mathop{\mathbf{scn}}H$ as the non-$\top$ elements (so that in particular $\top^{-}<\top$ in $\mathop{\mathbf{scn}}H$).

This construction is a special case of Artin–Wraith Glueing [28] [11, section A2.1, Example 2.1.12], which was used by Freyd to give, among other things, category-theoretic proofs of existence and disjunction properties of intuitionistic logic [14, p 250] (see Remark 15).

We need the following properties of Sierpiński cones.

1.  $\mathop{\mathbf{scn}}H$ is a Heyting algebra, with the Heyting implication for non-greatest elements given by

    $$h^{-}\mathbin{\shortrightarrow}k^{-}=\begin{cases}\top&\text{if \(h\leq k\)}\\ (h\mathbin{\shortrightarrow}k)^{-}&\text{otherwise}\end{cases}$$

    In fact $\mathop{\mathbf{scn}}H$ is a *local* Heyting algebra, in the sense that th set of its non-greatest elements has a join, namely $\top^{-}$:

    $$\forall u\in\mathop{\mathbf{scn}}H.\;{u<\top}\Leftrightarrow{u\leq\top^{-}}$$

    and in particular $\top$ is coprime in $\mathop{\mathbf{scn}}H$.

2.  The function $\mathrm{p}:\mathop{\mathbf{scn}}H\rightarrow H$ that maps $\top\in\mathop{\mathbf{scn}}H$ to $\top\in H$ and maps $h^{-}\in\mathop{\mathbf{scn}}H$ to $h\in H$ is a morphism of Heyting algebras. Furthermore, every isomorphism $\mathop{\mathbf{scn}}H\cong\mathop{\mathbf{scn}}H^{\prime}$ in $\mathbf{Heyt}$ restricts to an isomorphism $H\cong H^{\prime}$ that respects $\mathrm{p}$:

3.  The function $\mathrm{d}:H\rightarrow\mathop{\mathbf{scn}}H$ that maps $\top\in H$ to $\top\in\mathop{\mathbf{scn}}H$ and maps each $h<\top$ to $h^{-}$ preserves finite meets and Heyting implications. If $\top$ is coprime in $H$ then $\mathrm{d}$ also preserves finite joins and hence is a morphism of Heyting algebras.

## 3 Topos-Inadmissible Heyting Algebras

If $\mathscr{E}$ is a (locally small) topos [11], then its subobject classifier $\Omega_{\mathscr{E}}$ is a Heyting algebra object in $\mathscr{E}$ and hence the set of its truth values $\mathscr{E}(1,\Omega_{\mathscr{E}})$ is a Heyting algebra in the category $\mathbf{Set}$ of sets and functions (one that is isomorphic to the poset of subobjects of the terminal object $1$). Recall from the Introduction that we call a Heyting algebra *topos-admissible* if it is isomorphic to one of this form and *topos-inadmissible* otherwise.

###### Proposition 7.

The class of topos-admissible Heyting algebras is closed under taking quotients.

###### Proof.

If $F$ is a filter on $\mathscr{E}(1,\Omega_{\mathscr{E}})$, then $\mathscr{E}(1,\Omega_{\mathscr{E}})/F$ is isomorphic to $\mathscr{E}^{\prime}(1,\Omega_{\mathscr{E}^{\prime}})$ where $\mathscr{E}^{\prime}$ is the *filterquotient topos* [11, section A2.1, Example 2.1.13] formed from $\mathscr{E}$ and $F$. ∎

###### Theorem 8.

All free Heyting algebras with two or more generators are topos-inadmissible.
*(Note that $\mathbf{H}(0)$ and $\mathbf{H}(1)$, being complete Heyting algebras, are topos-admissible, via toposes of sheaves.)*

###### Proof.

Note that when $|X|\geq 2$, $\mathbf{H}(2)$ is a retract of $\mathbf{H}(X)$ and in particular a quotient of it. So the theorem follows by combining Proposition 7 with Propositions 11 and 12 below. ∎

Suppose $\mathscr{E}$ is a topos and that $G\subseteq\mathscr{E}(1,\Omega_{\mathscr{E}})$ is a finite set of its truth-values generating $\mathscr{E}(1,\Omega_{\mathscr{E}})$ as a Heyting algebra and containing a distinguished element $a$. Following [13, 26], consider the following sentence in the internal higher-order logic [11, chapter D4] of $\mathscr{E}$:

$$\forall x:\Omega.\;x\in\Omega_{G}\mathbin{\shortrightarrow}(x\vee(x\mathbin{\shortrightarrow}a))$$

where $\Omega_{G}$ is a term in the internal language expressing the intersection of all subsets of $\Omega_{\mathscr{E}}$ that contain each $g$ from the finite set $G$ and are closed under the operations $\bot$, $\wedge$, $\vee$ and $\mathbin{\shortrightarrow}$. So $\Omega_{G}$ is a way of describing the internal Heyting subalgebra of $\Omega_{\mathscr{E}}$ generated by the finite set of truth values $G$. The sentence (8) defines a truth value that we call

$$\partial(\mathscr{E},G,a):1\rightarrow\Omega_{\mathscr{E}}$$

For any $h\in\mathscr{E}(1,\Omega_{\mathscr{E}})$, we always have

$$\partial(\mathscr{E},G,a)\leq h\vee(h\mathbin{\shortrightarrow}a)$$

because of the way $\partial(\mathscr{E},G,a)$ is defined from (8). (Recall that we are assuming that $G$ generates $\mathscr{E}(1,\Omega_{\mathscr{E}})$, so one can prove by induction on the structure of a description of $h\in\mathscr{E}(1,\Omega_{\mathscr{E}})$ built up from the elements of $G$ using the Heyting algebra operations, that $h:1\rightarrow\Omega_{\mathscr{E}}$ factors through $\Omega_{G}\rightarrowtail\Omega_{\mathscr{E}}$.)

###### Definition 9.

Given a Heyting algebra $H$ with distinguished element $a\in H$, define the subset $\nabla(H,a)$ by:

$$\nabla(H,a)\triangleq\{h\vee(h\mathbin{\shortrightarrow}a)\mid h\in H\}$$

###### Lemma 10.

With $\mathscr{E}$, $G$ and $a$ as above, if $H\triangleq\mathscr{E}(1,\Omega_{\mathscr{E}})$ is a *finite* Heyting algebra then $\partial(\mathscr{E},G,a)$ is equal to the finite meet ${\wedge}\nabla(H,a)$.

###### Proof.

(See the proof of [26, Theorem 2].) We have $\partial(\mathscr{E},G,a)\leq{\wedge}\nabla(H,a)$ by (10). Conversely, to see that ${\wedge}\nabla(H,a)\leq\partial(\mathscr{E},G,a)$, suppose $H=\{h_{1},\ldots,h_{n}\}$ and in the internal language of $\mathscr{E}$ consider the subset $S=\{x:\Omega_{\mathscr{E}}\mid(x=h_{1})\vee\cdots\vee(x=h_{n})\}$. This is an internal Heyting subalgebra of $\Omega_{\mathscr{E}}$ containing $G$ and hence contains $\Omega_{G}$ by definition of the latter as an internal intersection of all such. Arguing in the internal higher-order logic: if ${\wedge}\nabla(H,a)$ holds then we have that $h_{i}\vee(h_{i}\mathbin{\shortrightarrow}a)$ holds for all $i=1,\ldots,n$; so if $x\in\Omega_{G}$, then $x\in S$, so $x=h_{i}$ for some $i$ and therefore $x\vee(x\mathbin{\shortrightarrow}a)$ holds because it is equal to $h_{i}\vee(h_{i}\mathbin{\shortrightarrow}a)$. So altogether ${\wedge}\nabla(H,a)$ implies (8), that is ${\wedge}\nabla(H,a)\leq\partial(\mathscr{E},G,a)$. ∎

###### Proposition 11.

If a finitely presented Heyting algebra $H$ is topos-admissible, then for any $a\in H$ the subset $\nabla(H,a)$ in (11) has a meet.

###### Proof.

Suppose $H=\mathscr{E}(1,\Omega_{\mathscr{E}})$ and $G\subseteq\mathscr{E}(1,\Omega_{\mathscr{E}})$ is a finite set generating $H$. Without loss of generality, we can assume $a\in G$. We will show that $\partial(\mathscr{E},G,a)$ is the meet of $\nabla(H,a)$. In view of (10), for this it suffices to show that if $m\in H$ is some lower bound for $\nabla(H,a)$, then $m\leq\partial(\mathscr{E},G,a)$, which by Proposition 4 is the same as showing $m\wedge c\leq\partial(\mathscr{E},G,a)\wedge c$ for all $c\in\mathrm{Fin}(H)$.

It is a fundamental property of toposes that the slice $\mathscr{E}/C$ of a topos $\mathscr{E}$ by an object $C$ is again a topos and that the pullback functor $\mathscr{E}\rightarrow\mathscr{E}/C$ is logical; see [11, section A2.3]. When $C\rightarrowtail 1$ is the extension of a truth value $c:1\rightarrow\Omega_{\mathscr{E}}$, then $\mathscr{E}\rightarrow\mathscr{E}/C$ corresponds to the translation between theories in higher-order logic obtained by adding $c$ as an axiom to the theory of $\mathscr{E}$ and $\mathscr{E}/C(1,\Omega_{\mathscr{E}/C})\cong\mathscr{E}(1,\Omega_{\mathscr{E}})/c=H/c\cong{\downarrow}_{H}(c)$. Under this isomorphism $\partial(\mathscr{E}/C,\{g\wedge c\mid g\in G\},a\wedge c)$ corresponds to $\partial(\mathscr{E},G,a)\wedge c$, because $\mathscr{E}\rightarrow\mathscr{E}/C$ preserves higher-order logic. Note that the truth values in $\mathscr{E}/C$ corresponding to $g\wedge c$ with $g\in G$ generate $\mathscr{E}/C(1,\Omega_{\mathscr{E}/C})$, because the latter is a quotient of $H$ and that is generated by $G$. If $c\in\mathrm{Fin}(H)$, then $\mathscr{E}/C(1,\Omega_{\mathscr{E}/C})\cong{\downarrow}_{H}(c)$ is finite and so by Lemma 10 (and the fact that $h\mathbin{\shortrightarrow}(a\wedge c)=h\mathbin{\shortrightarrow}a$ when $h\leq c$) we have

$$\partial(\mathscr{E},G,a)\wedge c={\wedge}\nabla({\downarrow}_{H}(c),a\wedge c)={\wedge}\{h\vee((h\mathbin{\shortrightarrow}a)\wedge c)\mid h\leq c\}$$

Now suppose $m\in H$ is some lower bound for $\nabla(H,a)$. Then for any $h\leq c$ we have $m\leq h\vee(h\mathbin{\shortrightarrow}a)$ and hence also $m\wedge c\leq(h\vee(h\mathbin{\shortrightarrow}a))\wedge c=h\vee((h\mathbin{\shortrightarrow}a)\wedge c)$; therefore (12) gives $m\wedge c\leq\partial(\mathscr{E},G,a)\wedge c$ for all $c\in\mathrm{Fin}(H)$, as required. ∎

###### Proposition 12.

When $H$ is the free Heyting algebra on two generators, $a\not=b$, the subset $\nabla(H,a)$ does not have a meet.

###### Proof.

Write $H_{b}$ for the subalgebra of $H$ generated by $b$. Thus $H_{b}$ is the image of the morphism $\mathbf{H}(1)\rightarrow H$ induced by mapping the unique element $0\in 1$ to $b$; and that is split by the morphism $H=\mathbf{H}\{a,b\}\rightarrow\mathbf{H}(1)$ induced by mapping $a$ to $\bot$ and $b$ to $0$. So $H_{b}$ is an isomorphic copy of $\mathbf{H}(1)$. For each $c\in\mathrm{Fin}(H_{b})$ consider the Sierpiński cone $\mathop{\mathbf{scn}}({\downarrow}_{H_{b}}(c))$. Let

$$f_{c}:H\rightarrow\mathop{\mathbf{scn}}({\downarrow}_{H_{b}}(c))$$

be the morphism from the free algebra $H$ that is induced by the function mapping $a$ to $c^{-}$ and $b$ to $(b\wedge c)^{-}$. Since $\mathop{\mathbf{scn}}({\downarrow}_{H_{b}}(c))$ is finite, by Proposition 2 there is some $\hat{c}\in H$ with $\ker f_{c}={\uparrow}_{H}(\hat{c})$.

The family $(\hat{c}\mid c\in\mathrm{Fin}(H_{b}))$ has the following properties:

- $\forall h\in H.\;{f_{c}(h)=\top}\Leftrightarrow{\hat{c}\leq h}$
  *Proof*: since $\ker f_{c}={\uparrow}_{H}(\hat{c})$.

- $\hat{c}$ is coprime.
  *Proof*: by (i), since the greatest element in a Sierpiński cone is coprime.

- $\hat{c}\not\leq a$
  *Proof*: by (i), since $f_{c}(a)=c^{-}\not=\top$.

- $\forall h\in H.\;\hat{c}\leq h\vee(h\mathbin{\shortrightarrow}a)$
  *Proof*: if $\hat{c}\leq h$ then $\hat{c}\leq h\vee(h\mathbin{\shortrightarrow}a)$; and if $\hat{c}\not\leq h$, then by (i) $f_{c}(h)<\top$ and hence from (7) we have $f_{c}(h)\leq c^{-}$, so that $f_{c}(h\mathbin{\shortrightarrow}a)=f_{c}(h)\mathbin{\shortrightarrow}f_{c}(a)=f_{c}(h)\mathbin{\shortrightarrow}c^{-}=\top$ and so by (i) again $\hat{c}\leq(h\mathbin{\shortrightarrow}a)\leq h\vee(h\mathbin{\shortrightarrow}a)$.

- $f_{c}$ is a surjection.
  *Proof*: since $f_{c}(\top)=\top$, to see that $f_{c}$ is a surjection it suffices to show that $S_{b}\triangleq\{h\in H_{b}\mid\exists h^{\prime}\in H.\;(h\wedge c)^{-}=f_{c}(h^{\prime})\}$ is the whole of $H_{b}$; but this is the case because $H_{b}$ is freely generated by $b$ and one can check that $S_{b}$ is a Heyting subalgebra of $H_{b}$ containing $b$ (closure of $S_{b}$ under Heyting implications uses (6) and the fact that when $h\wedge c\leq k\wedge c$ then $((h\mathbin{\shortrightarrow}k)\wedge c)^{-}=c^{-}=f_{c}(a)$).

- The Heyting algebra morphism $H_{b}\subseteq H\stackrel{{\scriptstyle f_{c}}}{{\rightarrow}}\mathop{\mathbf{scn}}({\downarrow}_{H_{b}}(c))\stackrel{{\scriptstyle\mathrm{p}}}{{\rightarrow}}{\downarrow}_{H_{b}}(c)$ (where $\mathrm{p}$ is as in 2.6(2)) is equal to the quotient morphism $q_{c}$ from (4).
  *Proof*: since $H_{b}$ is freely generated by $b$, it suffices to check that both morphisms map $b$ to $b\wedge c$.

- ${\hat{c}=\hat{c^{\prime}}}\Rightarrow{c=c^{\prime}}$
  *Proof*: if $\hat{c}=\hat{c^{\prime}}$, then $\ker f_{c}=\ker f_{c^{\prime}}$ and hence by (v), $f_{c}$ and $f_{c^{\prime}}$ are isomorphic quotients of $H$. So using 2.6(2) we get

  and hence by (vi) $q_{c}$ and $q_{c^{\prime}}$ are isomorphic quotients of $H_{b}$. Hence their kernels ${\uparrow}_{H_{b}}(c)$ and ${\uparrow}_{H_{b}}(c^{\prime})$ are equal and therefore $c=c^{\prime}$.

Now suppose that $\nabla(H,a)$ does have a meet in $H$, $m$ say. By (iv) we have that $\hat{c}\leq m$ for all $c\in\mathrm{Fin}(H_{b})$. By Proposition 6 we have $m={\vee}D$ with $D$ a finite set of coprimes; so by (ii), $\mathrm{Fin}(H_{b})$ can be expressed as a finite union $\textstyle\bigcup_{d\in D}\{c\in\mathrm{Fin}(H_{b})\mid\hat{c}\leq d\}$. But $\mathrm{Fin}(H_{b})$ is infinite by Corollary 5, since $H_{b}\cong\mathbf{H}(1)$ is infinite [23, 18]. Therefore by the pigeonhole principle, for some $d\in D$ there exist $c\not=c^{\prime}$ in $\mathrm{Fin}(H_{b})$ with $\hat{c}\leq d$ and $\hat{c^{\prime}}\leq d$. So we have $d\not\leq\hat{c}\mathbin{\shortrightarrow}a$, since otherwise $\hat{c}=\hat{c}\wedge d\leq a$ contradicting (iii); and similarly $d\not\leq\hat{c^{\prime}}\mathbin{\shortrightarrow}a$. But by assumption on $m$, we have $d\leq m\leq\hat{c}\vee(\hat{c}\mathbin{\shortrightarrow}a)$ and $d\leq m\leq\hat{c^{\prime}}\vee(\hat{c^{\prime}}\mathbin{\shortrightarrow}a)$. So since $d$ is coprime, we must have $d\leq\hat{c}$ and $d\leq\hat{c^{\prime}}$. Therefore $\hat{c}=d=\hat{c^{\prime}}$ and hence $c=c^{\prime}$ by (vii), contradiction. Thus $\nabla(H,a)$ cannot have a meet. ∎

#### Acknowledgement

As my first serious test of *Claude* [https://claude.ai], I fed Claude Opus 5.5 everything in this note up to the statement of Proposition 12 and asked it for a proof using the method of Sierpiński cones rather than the universal Kripke model of Bellissima [4]. The overall structure of the proof given here was the one it found, but I have cleaned up the details.

## Appendix A Proof of Proposition 6 using Sierpiński Cones

Suppose $H=\mathbf{H}(X)$ is a free Heyting algebra. We aim to show that every element of $H$ is a finite join of coprime elements.

###### Definition 13.

Define the size of a term $\varphi\in\Sigma(X)$ to be the number of symbols it contains. Thus $\mathop{size}:\Sigma(X)\rightarrow\mathbb{N}$ satisfies:

$$\displaystyle\mathop{size}(x) \displaystyle=1 \displaystyle(x\in X)$$

$$\displaystyle\mathop{size}({\vee}S) \displaystyle=1+\textstyle\sum_{\varphi\in S}\mathop{size}(\varphi)$$

$$\displaystyle\mathop{size}({\wedge}S) \displaystyle=1+\textstyle\sum_{\varphi\in S}\mathop{size}(\varphi)$$

$$\displaystyle\mathop{size}(\varphi\mathbin{\shortrightarrow}\psi) \displaystyle=1+\mathop{size}(\varphi)+\mathop{size}(\psi)$$

Then define the size of an element $h$ of the free algebra $H=\mathbf{H}(X)$ to be the minimal size of a term that represents it:

$$\mathop{size}(h)\triangleq\min\{\mathop{size}(\varphi)\mid h=[\varphi]\}$$

Say that $h$ is *formally ${\vee}$-reducible* if $h={\vee}S$ for some finite subset $S\subseteq H$ with $\forall k\in S.\;\mathop{size}(k)<\mathop{size}(h)$ (so that in particular $\bot={\vee}\emptyset$ is formally ${\vee}$-reducible). Say that $h$ is *formally ${\vee}$-irreducible* if it is not formally ${\vee}$-reducible.

Clearly if $c$ is a coprime then it is formally ${\vee}$-irreducible. Also, by well-founded induction on the size of $h$, we have that every $h$ is a finite join of elements that are formally ${\vee}$-irreducible. So to complete the proof of Proposition 6, we just have to prove that every formally $\vee$-irreducible element is a coprime. One can do so using Sierpiński cones.

Given $c\in H$, consider the Sierpiński cone $\mathop{\mathbf{scn}}({\downarrow}_{H}(c))$ and let $\hat{q}_{c}:H\rightarrow\mathop{\mathbf{scn}}({\downarrow}_{H}(c))$ be the Heyting algebra morphism induced by the following function $X\rightarrow\mathop{\mathbf{scn}}({\downarrow}_{H}(c))$:

$$x\in X\mapsto\begin{cases}\top&\text{if \(c\leq x\) in \(H\)}\\ (x\wedge c)^{-}&\text{otherwise}\end{cases}$$

(where we just write $x$ for $\eta_{X}(x)\in\mathbf{H}(X)=H$). Note that composing $\hat{q}_{c}$ with $\mathrm{p}:\mathop{\mathbf{scn}}({\downarrow}_{H}(c))\rightarrow{\downarrow}_{H}(c)$ we get a morphism of Heyting algebras that agrees with $q_{c}$ from (4) on $X$ and therefore

$$\mathrm{p}\circ\hat{q}_{c}=q_{c}$$

Define a binary relation ${\mathrel{\lhd}}\subseteq H\times H$ by:

$${c\mathrel{\lhd}h}\;\triangleq\;{\hat{q}_{c}(h)=\top}$$

###### Lemma 14.

An element $c\in H$ is coprime iff $c\mathrel{\lhd}c$.

###### Proof.

When $c$ is coprime, the greatest element of the Heyting algebra ${\downarrow}_{H}(c)$ is coprime and hence, as noted in 2.6(3), $\mathrm{d}:{\downarrow}_{H}(c)\rightarrow\mathop{\mathbf{scn}}({\downarrow}_{H}(c))$ is a morphism of Heyting algebras. Its composition with $q_{c}:H\rightarrow{\downarrow}_{H}(c)$ agrees with $\hat{q}_{c}$ on $X$ and hence $\mathrm{d}\circ q_{c}=\hat{q}_{c}$. Therefore $\hat{q}_{c}(c)=\mathrm{d}(q_{c}(c))=\mathrm{d}(\top)=\top$, that is $c\mathrel{\lhd}c$.

Conversely, suppose $c\mathrel{\lhd}c$, that is $\hat{q}_{c}(c)=\top$. If $S$ is a finite subset of $H$ with $c\leq{\vee}S$, then $\top=\hat{q}_{c}(c)\leq\hat{q}_{c}({\vee}S)={\vee}\{\hat{q}_{c}(h)\mid h\in S\}$. But as noted in 2.6(1), $\top$ is coprime in $\mathop{\mathbf{scn}}({\downarrow}_{H}(c))$ so that for some $h\in S$ we have $\top=\hat{q}_{c}(h)$. Therefore by (16), $c\wedge h=q_{c}(h)=\mathrm{p}(\hat{q}_{c}(h))=\mathrm{p}(\top)=c$, that is $c\leq h$. So $c$ is coprime. ∎

###### Remark 15.

Since $\hat{q}_{\top}$ preserves $\top$ we have $\top\mathrel{\lhd}\top$ and thus by the Lemma, *the greatest element of a free Heyting algebra is coprime*. This is an algebraic way of proving the disjunction property of intuitionistic propositional logic.

###### Lemma 16.

The relation (17) has the following properties for all $c,h,k\in H$, $x\in X$ and finite subsets $S\subseteq H$:

$$\displaystyle{c\mathrel{\lhd}h}\Rightarrow c\leq h$$

$$\displaystyle{c\mathrel{\lhd}x}\Leftrightarrow{c\leq x}$$

$$\displaystyle{c\mathrel{\lhd}{\wedge}S}\Leftrightarrow{\forall h\in S.\;c\mathrel{\lhd}h}$$

$$\displaystyle{c\mathrel{\lhd}{\vee}S}\Leftrightarrow{\exists h\in S.\;c\mathrel{\lhd}h}$$

$$\displaystyle{c\mathrel{\lhd}(h\mathbin{\shortrightarrow}k)}\Leftrightarrow{c\leq(h\mathbin{\shortrightarrow}k)}\mathrel{\&}({c\mathrel{\lhd}h}\Rightarrow{c\mathrel{\lhd}k})$$

(Properties (19)–(22) characterise the *Aczel slash relation [2]*.)

###### Proof.

Property (18) follows immediately from (16). Property (19) follows by definition of $\hat{q}_{c}$ on $X$. Properties (20) and (21) follow from the fact that $\hat{q}_{c}$ preserves finite meets and joins and that $\top$ is coprime in $\mathop{\mathbf{scn}}({\downarrow}_{H}(c))$. Finally, for (22) note that the left-to-right implication follows from (18) and the fact that $\hat{q}_{c}$ preserves Heyting implication. For the right-to-left implication, suppose $c\leq(h\mathbin{\shortrightarrow}k)$ and

$${c\mathrel{\lhd}h}\Rightarrow{c\mathrel{\lhd}k}$$

To prove $\top=\hat{q}_{c}(h\mathbin{\shortrightarrow}k)$, since $\hat{q}_{c}$ preserves Heyting implication, it suffices to show that $\hat{q}_{c}(h)\leq\hat{q}_{c}(k)$. If $\hat{q}_{c}(k)=\top$ there is nothing to prove, so suppose $\hat{q}_{c}(k)=(k^{\prime})^{-}$ for some $k^{\prime}\leq c$ and thus with $k^{\prime}=k\wedge c$ by (16). If $\hat{q}_{c}(h)=\top$ then we can use (23); so suppose $\hat{q}_{c}(h)=(h^{\prime})^{-}$ for some $h^{\prime}\leq c$ and thus with $h^{\prime}=h\wedge c$ by (16). But $c\leq(h\mathbin{\shortrightarrow}k)$ and therefore $h^{\prime}=h\wedge c\leq k\wedge c=k^{\prime}$. Hence $\hat{q}_{c}(h)=(h^{\prime})^{-}\leq(k^{\prime})^{-}=\hat{q}_{c}(k)$, as required. ∎

###### Proof of Proposition 6.

As noted above, we just need to prove that every formally $\vee$-irreducible element $c\in H=\mathbf{H}(X)$ is coprime, that is, satisfies $c\mathrel{\lhd}c$. Towards a contradiction, suppose $c$ satisfies $c\not\mathrel{\lhd}c$, but is formally $\vee$-irreducible. Let $\varphi\in\Sigma(X)$ be of minimal size among the terms satisfying $[\varphi]=c$. Consider the syntactic form of the term $\varphi$:

We cannot have $\varphi=x$ for some $x\in X$ by (19), because $c\not\mathrel{\lhd}c$.

We cannot have $\varphi={\vee}S$ for some finite subset $S\subseteq\Sigma(X)$, since in that case for each $\psi\in S$, $\mathop{size}(\psi)<1+\sum_{\theta\in S}\mathop{size}(\theta)=\mathop{size}(\varphi)=\mathop{size}(c)$, so $\mathop{size}[\psi]\leq\mathop{size}(\psi)<\mathop{size}(c)$ and $c={\vee}\{[\psi]\mid\psi\in S\}$, contradicting the assumption that $c$ is formally $\vee$-irreducible.

We cannot have $\varphi=\psi\mathbin{\shortrightarrow}\theta$, since in that case $\mathop{size}(\theta)<1+\mathop{size}(\psi)+\mathop{size}(\theta)=\mathop{size}(\varphi)$; but $c\not\mathrel{\lhd}c$ and $c=[\psi]\mathbin{\shortrightarrow}[\theta]$, so from (22) we must have $c\mathrel{\lhd}[\psi]$, so from (18) $c\leq[\psi]$ and hence $c=[\theta]$, contradicting the choice of $\varphi$ with minimal size representing $c$.

The only remaining possibility is that $\varphi={\wedge}S$ for some finite subset $S\subseteq\Sigma(X)$. Since $c\not\mathrel{\lhd}c$, by (20) it must be the case that $c\not\mathrel{\lhd}[\psi]$ for some $\psi\in S$. Since $c=[{\wedge}S]$ we have $c\leq[\psi]$. Write $S^{\prime}$ for $S-\{\psi\}$, and consider the syntactic form of the term $\psi$.

- It cannot be $x$ for some $x\in X$ by (19), because $c\not\mathrel{\lhd}[\psi]$.

- It cannot be ${\wedge}T$ for some finite subset $T\subseteq\Sigma(X)$, for in that case we have $c=[{\wedge}(S^{\prime}\cup T)]$ with $\mathop{size}({\wedge}(S^{\prime}\cup T))\leq 1+\sum_{\psi^{\prime}\in S^{\prime}}\mathop{size}(\psi^{\prime})+\sum_{\gamma\in T}\mathop{size}(\gamma)<1+\sum_{\psi^{\prime}\in S^{\prime}}\mathop{size}(\psi^{\prime})+\mathop{size}(\psi)=\mathop{size}(\varphi)=\mathop{size}(c)$, contradicting the choice of $\varphi$ with minimal size representing $c$.

- It cannot be ${\vee}T$ for some finite subset $T\subseteq\Sigma(X)$, for in that case we have

  $$c={\vee}\{[{\wedge}(S^{\prime}\cup\{\gamma\})]\mid\gamma\in T\}$$

  with for each $\gamma\in T$

  $$\displaystyle\mathop{size}[{\wedge}(S^{\prime}\cup\{\gamma\})] \displaystyle\leq\mathop{size}({\wedge}(S^{\prime}\cup\{\gamma\}))$$

  $$\displaystyle\leq 1+\textstyle\sum_{\psi^{\prime}\in S^{\prime}}\mathop{size}(\psi^{\prime})+\mathop{size}(\gamma)$$

  $$\displaystyle<1+\textstyle\sum_{\psi^{\prime}\in S^{\prime}}\mathop{size}(\psi^{\prime})+\mathop{size}(\psi)$$

  $$\displaystyle=1+\textstyle\sum_{\psi^{\prime}\in S}\mathop{size}(\psi^{\prime})=\mathop{size}(\varphi)=\mathop{size}c$$

  contradicting the formal ${\vee}$-irreducibility of $c$.

- It cannot be $\theta\mathbin{\shortrightarrow}\theta^{\prime}$, for then $c\not\mathrel{\lhd}[\psi]=[\theta]\mathbin{\shortrightarrow}[\theta^{\prime}]$ and $c\leq[\psi]=[\theta]\mathbin{\shortrightarrow}[\theta^{\prime}]$; so by (22) we must have $c\mathrel{\lhd}[\theta]$, hence $c\leq[\theta]$ by (18) and so $c=[{\wedge}(S^{\prime}\cup\{\theta^{\prime}\})]$ with $\mathop{size}({\wedge}(S^{\prime}\cup\{\theta^{\prime}\}))<\mathop{size}({\wedge}S)=\mathop{size}(c)$, contradicting the choice of $\varphi$ with minimal size representing $c$.

So in all cases we obtain a contradiction and thus it cannot be that $c\not\mathrel{\lhd}c$ holds when $c$ is formally ${\vee}$-irreducible, as required. ∎
