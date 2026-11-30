---
url: https://arxiv.org/abs/2611.35207v1
published: 2026-11-25T20:42:28+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Some new class of lattices related to normal and co-normal lattices

We introduce two new classes of bounded lattices, called $DA$-lattices and $DDA$-lattices, which are closely related to the classical notions of co-normal and normal lattices, respectively. A lattice $L$ is called a $DA$-lattice if, whenever $a\wedge b=0$, there exist $a_{1}\in\bot(a)$ and $b_{1}\in\bot(b)$ such that $\bot(a_{1})\cap\bot(b_{1})=\{0\}$, where $\bot(x)=\{y\in L:y\wedge x=0\}$, for $x\in L$. The dual notion is called a $DDA$-lattice. We investigate the relationships between these classes and several other lattice-theoretic properties. In particular, we observe that every co-normal lattice is a $DA$-lattice, whereas every normal lattice is a $DDA$-lattice. We also study the lattice $L^{\perp}=\{\bot(a):a\in L\}$ of principal annihilator ideals and prove that $L$ is a $DA$-lattice if and only if $L^{\perp}$ is a $DDA$-lattice. Moreover, we characterize quasi-complemented lattices in terms of the corresponding $\top$-property of $L^{\perp}$. We show that, in general, a lattice property and its dual need not be preserved under the passage from $L$ to $L^{\perp}$. For a completely regular Hausdorff space $X$, we prove that $Z(X)$ is a $DDA$-lattice if and only if $Z^{\circ}(X)$ is a $DDA$-lattice if and only if $X$ is a $WCF$-space. Finally, for a distributive lattice $L$, we establish that $L$ is a $DDA$-lattice if and only if $\Max L$ is Hausdorff, equivalently, normal. Examples are provided to illustrate and delimit our results.

## 1. Introduction

Normality is one of the fundamental separation properties in topology and has several important algebraic counterparts in lattice theory. In particular, the notion of a normal lattice provides an algebraic framework for studying normality through distributive lattices and their spectra. The notion of a co-normal lattice is closely related to our definition of a $DA$-lattice. Co-normal lattices were introduced by Cornish under the name of normal lattices and have been further studied in connection with minimal prime ideals, annihilator ideals, and topological representation theorems. For a distributive lattice $L$, co-normality admits several equivalent characterizations in terms of minimal prime ideals, while normality admits corresponding characterizations in terms of maximal prime ideals. Moreover, if $X$ is a $T_{1}$-space, then the lattice $\mathcal{C}(X)$ of closed subsets of $X$ is co-normal if and only if $X$ is normal. These classical results motivate the study of $DA$- and $DDA$-lattices and their connections with topological properties.

The purpose of this paper is to introduce and investigate two new classes of lattices which arise naturally from the annihilator operation. For a non-empty subset $A$ of a bounded lattice $L$, the set

$$\bot(A)=\{x\in L:x\wedge a=0,\forall a\in A\},$$

is called the *annihilator ideal* of $A$ in $L$. We use $\bot(a)$ (or $a^{\bot}$) instead of $\bot(\{a\})$. Clearly $\bot(A)=\bot({\downarrow}A)$ for every $A\subseteq L$, and if $L$ is a distributive lattice, then for every $A\subseteq L$, we have $\bot(A)=\bot(<A>)$ where $<A>$ is the ideal in $L$ induced by $A$. The dual notion of $\bot(A)$ is denoted by $\top(A)$ which is the set

$$\top(A)=\{x\in L:x\vee a=1,\forall a\in A\}.$$

We also use $\top(a)$ (or $a^{\top}$) instead of $\top(\{a\})$. If $L$ is a bounded distributive lattice, then $\bot(A)$ (resp., $\top(A)$) is indeed an ideal (resp., filter) of $L$. We call a bounded lattice $L$ a $DA$-lattice if, for every $a,b\in L$ satisfying $a\wedge b=0$, there exist $a_{1}\in\bot(a)$ and $b_{1}\in\bot(b)$ such that $\bot(a_{1})\cap\bot(b_{1})=\{0\}$. The dual notion is called a $DDA$-lattice. Thus, $L$ is a $DDA$-lattice if, whenever $a\vee b=1$, there exist $a_{1},b_{1}\in L$ such that

$$\top(a_{1})\cap\top(b_{1})=\{1\}\quad\text{and}\quad a\vee a_{1}=b\vee b_{1}=1.$$

The terminology is motivated by the fact that $DA$ and $DDA$ are dual to one another. These definitions are weaker than the corresponding co-normal and normal conditions, respectively, and therefore provide new classes naturally situated between several familiar classes of lattices.

The first part of the paper investigates the basic properties of $DA$-lattices. We show that every co-normal lattice is a $DA$-lattice. We also introduce a related class, called a $\perp$-lattice. A lattice $L$ is a $\perp$-lattice if, for every $a\in L$, there exists $b\in\bot(a)$ such that $\bot(b)=\bot(\bot(a))=\bot^{2}(a)$. Equivalently, for every $a\in L$, there exists $b\in\bot(a)$ such that $\bot(a)\cap\bot(b)={0}$. Every $\perp$-lattice is a $DA$-lattice, and every pseudocomplemented lattice is a $\perp$-lattice. We also obtain connections with dense and quasi-complemented lattices. In particular, for a distributive lattice, the $\perp$-property coincides with the quasi-complemented property. These results show that the $\perp$-lattice condition provides a natural intermediate notion between pseudocomplementation and the $DA$-property.

We next investigate topological realizations of the new classes. For a $T_{1}$-space $X$, we prove that the lattice $\mathcal{C}(X)$ of closed subsets of $X$ is a $DA$-lattice if and only if $X$ is normal (Proposition 3.1.6). Thus, the $DA$-property provides a lattice-theoretic formulation of normality for the lattice of closed sets. On the other hand, $\mathcal{C}(X)$ is a $\perp$-lattice if and only if $X$ is locally indiscrete (Proposition 3.1.7). The dual results are obtained for the lattice of open subsets. These characterizations illustrate that the new notions are closely connected with classical topological separation properties.

We then apply the theory to lattices naturally associated with completely regular Hausdorff spaces. In particular, we study the lattices $\operatorname{Coz}(X)$, $Z(X)$, and $Z^{\circ}(X)$ consisting of cozero-sets, zero-sets, and the interiors of zero-sets, respectively. We prove that several apparently different conditions are equivalent: $X$ is a $WCF$-space if and only if $\operatorname{Coz}(X)$ is a $DA$-lattice if and only if both lattices $Z(X)$ and $Z^{\circ}(X)$ are $DDA$-lattices (Theorem 4.1.7). Thus, the new lattice-theoretic properties give a unified description of the $WCF$-space condition.

The dual theory is developed in the next part of the paper. Using the filter $\top(a)=\{x\in L:x\vee a=1\}$, we introduce the corresponding notion of a $\top$-lattice. It is easily seen that $L$ is a $DA$-lattice if and only if its dual lattice is a $DDA$-lattice, while $L$ is a $\perp$-lattice if and only if its dual is a $\top$-lattice. Every normal lattice is a $DDA$-lattice, and every $\top$-lattice is a $DDA$-lattice. These duality results lead to further examples and clarify the position of the new classes among normal, co-normal, and related lattices.

Another important application concerns rings and their associated ideal lattices. For a commutative ring $R$, we study the lattice $Id(R)$ of ideals of $R$ using the Zariski topologies on $\Spec(R)$, $\Max(R)$, and $\Min(R)$.

For a reduced ring $R$, the lattice $Id(R)$ is a $DA$-lattice; in addition, several connections with co-normality and extremal disconnectedness are obtained. In contrast, the $DDA$-property is governed by the maximal spectrum. More precisely, we prove that

$$Id(R)\text{ is a }DDA\text{-lattice}\quad\Longleftrightarrow\quad\Max(R)\text{ is a normal space, (Theorem \ref{25})}.$$

This gives a topological characterization of the $DDA$-property for ideal lattices and provides a useful application of the new lattice concepts to commutative ring theory.

Finally, we associate with every distributive lattice $L$ the lattice

$$L^{\bot}=\{a^{\bot}:~a\in L\}=\{\bot(a):~a\in L\},$$

of principal annihilator ideals. It is proved that $L$ is a $DA$-lattice if and only if $L^{\perp}$ is a $DDA$-lattice (Theorem 5.1.4). We show that $L^{\perp}$ is a distributive lattice and investigate its relationship with the lattice of annihilator ideals $A(L)$. In particular, $A(L)$ is always a Boolean algebra, while $L^{\perp}$ is closely related to the dual of $L$ through a natural quotient construction. We further establish that, for a distributive lattice $L$, $L$ is co-normal precisely when $L^{\perp}$ is a sublattice of the ideal lattice $I(L)$.

The paper is organized as follows. Section 2 recalls the basic terminology and results concerning normal and co-normal lattices, annihilators, and the topological lattices used throughout the paper. Section 3 introduces $DA$-lattices and $\perp$-lattices and establishes their fundamental properties and topological applications. Section 4 develops the dual theory of $DDA$-lattices and $\top$-lattices and applies it to topological spaces and commutative rings. Section 5 studies the lattice $L^{\perp}$ and the lattice of annihilator ideals of a distributive lattice, obtaining further structural and duality results.

## 2. Preliminaries

We collect some terminology and results that will be needed in what follows. For known concepts that we do not define here, we refer the reader to [9, 10] for lattice-theoretic concepts, to [10, 20] for topological spaces.

### 2.1. Basic lattice concepts

A partially ordered set (poset) $L$ is called a *lattice* if any two elements $a,b\in L$ have a least upper bound $a\vee b$ and a greatest lower bound $a\wedge b$. A lattice $L$ is called *complete* if every subset $S\subseteq L$ has a least upper bound $\bigvee S$. A map $f:L\to M$ between lattices is called a *lattice homomorphism* if $f(a\vee b)=f(a)\vee f(b)$ and $f(a\wedge b)=f(a)\wedge f(b)$ for all $a,b\in L$. A lattice $L$ is called *distributive* if the identity

$$a\wedge(b\vee c)=(a\wedge b)\vee(a\wedge c)$$

holds, for all $a,b,c\in L$. The distributive law above and its dual are equivalent. If they exist, we denote the top and bottom elements of a lattice by $1$ and $0$, respectively, and call $L$ *bounded* when both exist. Most of the distributive lattices considered in this paper are bounded. An element $a$ of a bounded lattice $L$ is called *complemented* if there exists an element $a^{\prime}\in L$ such that:

$$a\wedge a^{\prime}=0\quad\text{and}\quad a\vee a^{\prime}=1.$$

If, in addition, $L$ is distributive, then such an element $a^{\prime}$ is unique and is called the *complement* of $a$. A *Boolean algebra* is a bounded distributive lattice $L$ in which every $a\in L$ is complemented. The *pseudocomplement* of an element $a\in L$, when it exists, is denoted by $a^{*}$. It is the largest element $b\in L$ such that $a\wedge b=0$. If every element of a lattice $L$ has a pseudocomplement, then $L$ is called a *pseudocomplemented lattice*. For a lattice $(L,\leq)$, $L^{op}=(L,\geq)$.

###### Proposition 2.1.1.

(Principle of Duality). Let $\mathcal{C}$ be a family of partially ordered sets closed under the formation of dual; that is, $X^{op}\in\mathcal{C}$ for every $X\in\mathcal{C}$. If a property $P$ holds for every member of $\mathcal{C}$, then its dual property $DP$ also holds for every member of $\mathcal{C}$.

### 2.2. The ideal lattice

An *ideal* in a bounded lattice $L$ is a subset $I\subseteq L$ satisfying:

- (1) $0\in I$,

- (2) $a,b\in I\Rightarrow a\vee b\in I$,

- (3) $b\leq a$ and $a\in I\Rightarrow b\in I$.

Clearly, a non-empty subset $I$ of $L$ is an ideal if and only if for every $a,b\in I$, we have $a\vee b\in I~\Leftrightarrow~a,b\in I$. For a distributive lattice $L$, the family $I(L)$ of all ideals, ordered by inclusion, forms a frame. Meets in $I(L)$ are given by set-theoretic intersection, and the join of a family $\mathcal{J}\subseteq I(L)$ is given by the formula

$$\bigvee\mathcal{J}=\bigcup\{I_{1}\vee I_{2}\vee\cdots\vee I_{n}\mid I_{1},I_{2},\ldots,I_{n}\in\mathcal{J},\,n\in\mathbb{N}\},$$

where

$$I_{1}\vee I_{2}\vee\cdots\vee I_{n}=\{i_{1}\vee i_{2}\vee\cdots\vee i_{n}\mid i_{k}\in I_{k}\text{ for }1\leq k\leq n\}.$$

In particular, if $\mathcal{J}$ is directed, then $\bigvee\mathcal{J}=\bigcup\mathcal{J}.$ In general, it is customary to refer to $I(L)$ as the *ideal lattice* of $L$. We have the following result so.

###### Corollary 2.2.1.

[9, Corollary 104] A lattice $L$ is distributive if and only if for any two ideals $I,J$ of $L$:

$$I\vee J=\{i\vee j:i\in I,j\in J\}.$$

It is well-known that for $a$ in a distributive lattice $L$, $\bot(a)=\{x\in L:x\wedge a=0\}$ is an ideal. Indeed, it is an annihilator ideal. Thus, for $a,b\in L$, we write $\bot(a)\wedge\bot(b)$ for the intersection, $\bot(a)\cap\bot(b)$, of these two ideals, and $\bot(a)\vee\bot(b)$ for their join in the ideal lattice of $L$. Also, for $a\in L$, we have $\top(a)=\{x\in L:x\vee a=1\}$. It is easily seen that if $L$ is a distributive lattice, then $\top(a)$ is a filter on $L$.

For subsets $R,S$ of a lattice $L$, $R\overline{\wedge}S=\{a\wedge b:a\in R~\text{and}~b\in S\}$, $R\underline{\vee}S=\{a\vee b:a\in R~\text{and}~b\in S\}$ and we know that for a subset $R$ of $L$, $\bot(R)=\{x\in L:x\wedge y=0,~\forall y\in R\}$. It is easy to see that $\bot(R)=\bot^{3}(R)$.

###### Lemma 2.2.2.

Let $L$ be a lattice and $a,b\in L$.

- (1) $a\wedge b=0$ if and only if $\bot^{2}(a)\wedge\bot^{2}(b)=\{0\}$.

- (2) $a\vee b=1$ if and only if $\top^{2}(a)\wedge\top^{2}(b)=\{1\}$.

- (3) If $L$ is a distributive lattice, then $\bot(a\vee b)=\bot(a)\wedge\bot(b)$.

- (4) If $L$ is a pseudocomplemented lattice, then $\bot(a)\wedge\bot(b)=\{0\}$ if and only if $a^{*}\wedge b^{*}=0$.

- (5) A lattice $L$ is pseudocomplemented if and only if for each $a\in L$ there exists $b\in L$ such that $\bot(a)=\downarrow b$.

###### Proof.

(1) We prove the statement in a slightly more general form. For $R,S\subseteq L$, we have

$$R\overline{\wedge}S=\{0\}~\Leftrightarrow~R\subseteq\bot(S)\Leftrightarrow~R\overline{\wedge}\bot^{2}(S)=\{0\}~\Leftrightarrow~\bot^{2}(S)\subseteq\bot(R)\Leftrightarrow~\bot^{2}(R)\overline{\wedge}\bot^{2}(S)=\{0\}.$$

Taking $R=\{a\}$ and $S=\{b\}$ yields the desired result.

(2) The proof is evident, by the part (1) and Proposition 2.1.1.

(3) This is immediate from distributivity.

(4)$\Rightarrow$ Assume that $c=a^{*}\wedge b^{*}$. Thus, $c\in\bot(a)\cap\bot(b)=\{0\}$ and so $c=0$.

$\Leftarrow$ Suppose that $x\in\bot(a)\wedge\bot(b)$. Then, $x\wedge a=x\wedge b=0$. This implies $x\leq a^{*}\wedge b^{*}=0$.

(5)$\Rightarrow$ Let $a\in L$. Set $b=a^{*}$. Then, we have $b\in\bot(a)$ and $x\in\bot(a)$ implies $x\leq a^{*}=b$. Hence, $\bot(a)=\downarrow b$.

(5)$\Leftarrow$ Let $a\in L$. By hypothesis, there exists $b\in L$ such that $\bot(a)=\downarrow b$. Clearly, $b=\max(\bot(a))=a^{*}$. ∎

###### Proposition 2.2.3.

Let $B$ be a Boolean algebra, and let $L\subseteq B$ be a lattice with respect to the order inherited from $B$. Put

$$L^{\prime}=\{a^{\prime}\in B:a\in L\},$$

where $a^{\prime}$ denotes the complement of $a$ in $B$. Then the following statements hold.

- (1) The ordered sets $(L,\geq)$ and $(L^{\prime},\leq)$ are order-isomorphic.

- (2) The set $L^{\prime}$ is a lattice with the operations

  $$a^{\prime}\vee_{L^{\prime}}b^{\prime}=(a\wedge_{L}b)^{\prime},\qquad a^{\prime}\wedge_{L^{\prime}}b^{\prime}=(a\vee_{L}b)^{\prime},$$

  for all $a,b\in L$. Moreover, $L^{\prime}$ is isomorphic to the dual lattice $L^{op}$.

- (3) If $L$ is a sublattice of $B$, then the lattice operations in $L^{\prime}$ coincide with those inherited from $B$; that is,

  $$a^{\prime}\vee_{L^{\prime}}b^{\prime}=a^{\prime}\vee_{B}b^{\prime}\qquad\text{and}\qquad a^{\prime}\wedge_{L^{\prime}}b^{\prime}=a^{\prime}\wedge_{B}b^{\prime}$$

  for all $a,b\in L$.

###### Proof.

(1) Define

$$f:L\longrightarrow L^{\prime},\qquad\text{by}~\qquad f(a)=a^{\prime}.$$

Clearly, $f$ is bijective. Moreover, for all $a,b\in L$,

$$a\leq_{L^{op}}b\iff b\leq_{L}a\iff a^{\prime}\leq_{B}b^{\prime}\iff f(a)\leq f(b).$$

Hence, $f$ is an order isomorphism from $L^{op}$ onto $L^{\prime}$.

(2) Since $f:L^{op}\to L^{\prime}$ is an order isomorphism, it preserves joins and meets. Therefore, for all $a,b\in L$,

$$a^{\prime}\vee_{L^{\prime}}b^{\prime}=f(a)\vee_{L^{\prime}}f(b)=f(a\wedge_{L}b)=(a\wedge_{L}b)^{\prime},$$

and

$$a^{\prime}\wedge_{L^{\prime}}b^{\prime}=f(a)\wedge_{L^{\prime}}f(b)=f(a\vee_{L}b)=(a\vee_{L}b)^{\prime}.$$

Thus $L^{\prime}$ is a lattice isomorphic to $L^{op}$.

(3) Suppose that $L$ is a sublattice of $B$. Then

$$a\wedge_{L}b=a\wedge_{B}b\qquad\text{and}\qquad a\vee_{L}b=a\vee_{B}b.$$

Hence, by De Morgan’s laws,

$$a^{\prime}\vee_{L^{\prime}}b^{\prime}=(a\wedge_{L}b)^{\prime}=(a\wedge_{B}b)^{\prime}=a^{\prime}\vee_{B}b^{\prime},$$

and similarly,

$$a^{\prime}\wedge_{L^{\prime}}b^{\prime}=(a\vee_{L}b)^{\prime}=(a\vee_{B}b)^{\prime}=a^{\prime}\wedge_{B}b^{\prime}.$$

Therefore, the operations of $L^{\prime}$ agree with the operations inherited from $B$. ∎

### 2.3. Normal (resp, co-normal) lattices

Recall from [12, 3.6], a distributive lattice $L$ is called a *normal lattice* if $a,b\in L$ satisfy $a\vee b=1$, there exist $a_{1},b_{1}\in L$ such that $a_{1}\wedge b_{1}=0$ and $a\vee a_{1}=b\vee b_{1}=1$.

*Co-normal* lattices were introduced by Cornish in [6], under the name normal lattice and characterised in [6, Theorem 2.4 $(b)\Leftrightarrow(h)$] as those distributive lattices $(L,\wedge,\vee,0,1)$ satisfying the condition that, for all $a,b\in L$ with $a\wedge b=0$ there exist $x,y\in L$ such that $x\vee y=1$ and $x\wedge a=y\wedge b=0$. Such lattices have been further studied in [3, 5, 13, 14, 17, 18]. As observed in [1], it is preferable to call this class of lattices *co-normal lattices*, since the term ‘normal” refers to the dual property. Trivially, every Boolean algebra is a co-normal lattice. It was mention in [6] that the lattice of closed sets of a $T_{1}$-space is co-normal if and only if the space is normal. We recall below some well-known results concerning normal and co-normal lattices that will be used throughout the paper.

###### Lemma 2.3.1.

[12, Proposition 3.7] For a distributive lattice $L$ the following statements are equivalent.

- (1) $L$ is a normal lattice.

- (2) Every prime ideal in $L$ is contained in a unique maximal ideal.

- (3) The inclusion map from $\Max L$ to $\Spec L$ is a split monomorphism.

###### Theorem 2.3.2.

[12, 3.6] The following statements hold.

- (1) A topological space $X$ is normal if and only if the lattice $\Omega(X)$ ($\mathcal{O}(X)$) is normal.

- (2) If $L$ is a distributive lattice, then $\Max L$ is a compact $T_{1}$-space.

- (3) If $L$ is a normal lattice, then $\Max L$ is a Hausdorff space.

###### Theorem 2.3.3.

[6, Theorem 2.4] The following statements for a distributive lattice $L$ are equivalent.

- (1) The lattice $L$ is co-normal.

- (2) Any two distant minimal prime ideals are comaximal.

- (3) For any $x,y\in L$, $x\wedge y=0$ implies $\bot(x)$ and $\bot(y)$ are comaximal.

- (4) For any $x,y\in L$, $\bot(x\wedge y)=\bot(x)\vee\bot(y)$.

- (5) Each maximal ideal contains a unique minimal prime ideal.

- (6) Each prime ideal contains a unique minimal prime ideal.

### 2.4. Rings of Continuous Functions and Topological Concepts

In this paper, $C(X)$ (resp., $C^{*}(X)$) is denoted by the ring of all (resp., all bounded) real-valued continuous functions on a completely regular Hausdorff space $X$. For each $f\in C(X)$, the set $f^{-1}(\{0\})$ is called the *zero-set* of $f$, and is denoted by $Z(f)$, while $\mathrm{Coz}(f)=X\setminus Z(f)$ is the *cozero-set* of $f$. The set of all zero-sets in $X$, $Z(X)$, partially ordered by inclusion and with the following operations is a distributive lattice,

$$Z(f)\vee Z(g)=Z(fg),~\text{and}~Z(f)\wedge Z(g)=Z(f)\cap Z(g),~\text{where}~Z(f),Z(g)\in Z(X).$$

Also, the set of all cozero-sets in $X$, denoted by $\operatorname{Coz}(X)$, partially ordered by inclusion and equipped with the following operations, forms a distributive lattice:

$$\operatorname{Coz}(f)\wedge\operatorname{Coz}(g)=\operatorname{Coz}(fg)\quad\text{and}\quad\operatorname{Coz}(f)\vee\operatorname{Coz}(g)=\operatorname{Coz}(f)\cup\operatorname{Coz}(g),~\text{where}~f,g\in C(X).$$

For $A\subseteq X$, the closure of $A$ in $X$ ($\cl_{X}A$) is denoted by $\overline{A}$ and the interior of $A$ in $X$ ($\inte_{X}A$) is denoted by $A^{\circ}$, see [7].

A space $X$ is cozero complemented if, given any cozero set $U$, there is a disjoint cozero set $V$ such that $U\cup V$ is dense in $X$. There are many equivalent algebraic or topological conditions for cozero complemented spaces, see [11] and [19].

Recall from [3] that a topological space $X$ is a $WCF$-space if every pair of disjoint cozero-sets in $X$ can be separated by two disjoint $Z^{\circ}$-sets. That is, if $\mathrm{Coz}(f)$ and $\mathrm{Coz}(g)$ are two disjoint cozero-sets in $X$, then there exist two zero-sets $Z(f_{1})$ and $Z(f_{2})$ containing $\mathrm{Coz}(f)$ and $\mathrm{Coz}(g)$, respectively such that $Z^{\circ}(f_{1})\cap Z^{\circ}(f_{2})=\emptyset$.

Recall from [10] that if $L$ is a pseudocomplement lattice and $a,b\in L$, then $(a\wedge b)^{**}=a^{**}\wedge b^{**}$. We apply this fact in the following result to the lattice of open (resp., closed) subsets of a topological space $X$, denoted by $\mathcal{O}(X)$ (resp., $\mathcal{C}(X)$). Before, we note that if $X$ is a topological space and $U\in\mathcal{O}(X)$, then $U^{**}=\inte_{X}\cl_{X}(U)$. The lattice of open subsets is also denoted by $\Omega(X)$.

###### Lemma 2.4.1.

The following statements hold.

- (1) If $A,B\in\mathcal{O}(X)$ (resp., $A,B\in\mathcal{C}(X)$), then

  $$\inte_{X}\cl_{X}(A\cap B)=\inte_{X}\cl_{X}A\cap\inte_{X}\cl_{X}B~(\text{resp}.,\cl_{X}\inte_{X}(A\cup B)=\cl_{X}\inte_{X}A\cup\cl_{X}\inte_{X}B).$$

- (2) $U$ and $V$ are disjoint open sets in a space $X$, if and only if $\inte\cl(U)\cap\inte\cl(V)=\emptyset$.

###### Lemma 2.4.2.

Let $X$ be a topological space. Suppose $\mathcal{U}\subseteq\mathcal{O}(X)$ (respectively, $\mathcal{F}\subseteq\mathcal{C}(X)$) is a sublattice of $\mathcal{O}(X)$ (respectively, of $\mathcal{C}(X)$). Then the following statements hold.

- (1) The set $\overline{\mathcal{U}}=\{\overline{U}:U\in\mathcal{U}\}$, equipped with the operations

  $$\overline{U}\wedge\overline{V}=\overline{U\cap V}\quad\text{and}\quad\overline{U}\vee\overline{V}=\overline{U\cup V}$$

  for all $U,V\in\mathcal{U}$, is a bounded distributive lattice.

- (2) The set $\mathcal{F}^{\circ}=\{F^{\circ}:F\in\mathcal{F}\}$, equipped with the operations

  $$F^{\circ}\wedge H^{\circ}=(F\cap H)^{\circ}\quad\text{and}\quad F^{\circ}\vee H^{\circ}=(F\cup H)^{\circ}$$

  for all $F,H\in\mathcal{F}$, is a bounded distributive lattice.

- (3) The set $\overline{\mathcal{U}}^{{}^{\circ}}=\{\overline{U}^{{}^{\circ}}:U\in\mathcal{U}\}$, equipped with the operations

  $$\overline{U}^{{}^{\circ}}\wedge\overline{V}^{{}^{\circ}}=\overline{U\cap V}^{{}^{\circ}}\quad\text{and}\quad\overline{U}^{{}^{\circ}}\vee\overline{V}^{{}^{\circ}}=\overline{U\cup V}^{{}^{\circ}}$$

  for all $U,V\in\mathcal{U}$, is a bounded distributive lattice. Indeed, $\overline{\mathcal{U}}^{{}^{\circ}}$ is a sublattice of the lattice of regular open sets.

- (4) The set $\overline{\mathcal{F}^{{}^{\circ}}}=\{\overline{F^{{}^{\circ}}}:F\in\mathcal{F}\}$, equipped with the operations

  $$\overline{F^{{}^{\circ}}}\wedge\overline{H^{{}^{\circ}}}=\overline{(F\cap H)^{{}^{\circ}}}\quad\text{and}\quad\overline{F^{{}^{\circ}}}\vee\overline{H^{{}^{\circ}}}=\overline{(F\cup H)^{{}^{\circ}}}$$

  for all $F,H\in\mathcal{F}$, is a bounded distributive lattice. Indeed, $\overline{\mathcal{F}^{{}^{\circ}}}$ is a sublattice of the lattice of regular closed sets.

###### Proof.

(1) Clearly, $\overline{U\cap V}$ is a lower bound of $\{\overline{U},\overline{V}\}$. Now let $\overline{W}$ be a lower bound of $\{\overline{U},\overline{V}\}$, where $W\in\mathcal{U}$. Then we have

$$\overline{W}\subseteq\overline{U}\cap\overline{V}.$$

Taking interiors and closures, we obtain

$$W\subseteq\overline{W}^{{}^{\circ}}\subseteq\overline{U}^{{}^{\circ}}\cap\overline{V}^{{}^{\circ}}=\overline{U\cap V}^{{}^{\circ}}\subseteq\overline{U\cap V}.$$

Thus $\overline{W}\subseteq\overline{U\cap V}$, and hence $\overline{U\cap V}=\overline{U}\wedge\overline{V}$.

Since $\overline{U\cup V}=\overline{U}\cup\overline{V}$, the second operation is immediate. For distributivity, let $U,V,W\in\mathcal{U}$. Then

$$\overline{U}\wedge(\overline{V}\vee\overline{W})=\overline{U}\wedge\overline{V\cup W}=\overline{U\cap(V\cup W)}=\overline{(U\cap V)\cup(U\cap W)}=\overline{U\cap V}\cup\overline{U\cap W}=(\overline{U}\wedge\overline{V})\vee(\overline{U}\wedge\overline{W}).$$

Hence $\overline{\mathcal{U}}$ is distributive. The bounds are $\overline{\varnothing}=\varnothing$ and $\overline{X}=X$, so it is bounded.

(2) The proof is similar to (1).

(3) The proof is similar to (1).

(4) The proof is similar to (1). ∎

###### Lemma 2.4.3.

Let $X$ be a topological space. Then, the following statements hold:

- (1) The set $\overline{\operatorname{Coz}(X)}=\{\overline{\operatorname{Coz}(f)}:f\in C(X)\}$, partially ordered by inclusion, is a bounded distributive lattice with the following operations:

  $$\overline{\operatorname{Coz}(f)}\vee\overline{\operatorname{Coz}(g)}=\overline{\operatorname{Coz}(f^{2}+g^{2})}\quad\text{and}\quad\overline{\operatorname{Coz}(f)}\wedge\overline{\operatorname{Coz}(g)}=\overline{\operatorname{Coz}(fg)},$$

  for all $f,g\in C(X)$.

- (2) The set $Z^{\circ}(X)=\{Z^{\circ}(f):f\in C(X)\}$, partially ordered by inclusion, is a bounded distributive lattice with the following operations:

  $$Z^{\circ}(f)\wedge Z^{\circ}(g)=Z^{\circ}(f^{2}+g^{2})\quad\text{and}\quad Z^{\circ}(f)\vee Z^{\circ}(g)=Z^{\circ}(fg),$$

  for all $f,g\in C(X)$.

###### Proof.

(1) This follows immediately from Part (1) of Lemma 2.4.2.

(2) This follows from Part (1) by taking complements. See also [17]. ∎

## 3. $DA$-lattice

### 3.1. DA-lattice and $\perp$-lattice

###### Definition 3.1.1.

A Lattice $L$ is called a $DA$-lattice if for each $a,b\in L$ with $a\wedge b=0$, there is $(a_{1},b_{1})\in\bot(a)\times\bot(b)$ such that $\bot(a_{1})\wedge\bot(b_{1})=\{0\}$.

###### Definition 3.1.2.

A Lattice $L$ is called a $\perp$-lattice if for every $a\in L$, there exists $b\in\bot(a)$ such that

$$\bot(b)=\bot(\bot(a))=\bot^{2}(a).$$

Clearly, a lattice $L$ is a $\perp$-lattice if and only if for each $a\in L$ there exists $b\in\bot(a)$ such that $\bot(a)\wedge\bot(b)=\{0\}$.

###### Lemma 3.1.3.

The following statements hold.

- (1) Every co-normal lattice is a $DA$-lattice.

- (2) If $L$ is a $\perp$-lattice, then it is a $DA$-lattice.

- (3) If $L$ is a pseudocomplemented lattice, then $L$ is a $\perp$-lattice and so a $DA$-lattice.

- (4) Every dense lattice is a $\perp$-lattice and hence a $DA$-lattice.

- (5) For every distributive lattice $L$, the ideal lattice, $I(L)$, is a pseudocomplemented lattice and so a $DA$-lattice.

###### Proof.

(1) Assume $a,b\in L$ with $a\wedge b=0$. Then, by hypothesis, there are $a_{1},b_{1}\in L$ such that $a_{1}\vee b_{1}=1$ and $a\wedge a_{1}=b\wedge b_{1}=0$. Since $L$ is a distributive lattice, $a_{1}\vee b_{1}=1$ implies $\bot(a_{1})\wedge\bot(b_{1})=\bot(a_{1}\vee b_{1})=0$, by Lemma 2.2.2(2). Hence, $L$ is a $DA$-lattice.

(2) Suppose that $L$ is a $\perp$-lattice and $a\wedge b=0$. By the hypothesis, there exist $(a_{1},b_{1})\in\bot(a)\times\bot(b)$ such that $\bot(a_{1})=\bot^{2}(a)$ and $\bot(b_{1})=\bot^{2}(b)$. Clearly, $a\in\bot(a_{1})$, $b\in\bot(b_{1})$ and we have

$$\bot(a_{1})\cap\bot(b_{1})=\bot^{2}(a)\cap\bot^{2}(b)=\{0\},$$

by Lemma 2.2.2(1). Hence, $L$ is a $DA$-lattice.

(3) By Lemma 2.2.2, $\bot(a^{*})=\bot({\downarrow}a^{*})=\bot(\bot(a))=\bot^{2}(a)$, so we are done.

(4) Assume that $L$ is a dense lattice and $x\in L$. If $x=0$, then $1\in\bot(0)$ and $\bot(1)=\{0\}=\bot^{2}(0)$, and so we are done. Now, assume that $x\neq 0$. Then, by hypothesis, $\bot(x)=\{0\}$ and $\bot(0)=\bot^{2}(x)$.

(5) By [18, Lemma 3.2.1(1)], for each $I\in I(L)$, we have $I^{*}=\bot(I)$. Thus, $I(L)$ is a pseudo-complemented lattice, see also [10, Lemma 1.2]. So, we are done by Part (3). ∎

###### Example 3.1.4.

(1) It is well-known that $Z(X)$, the lattice of zero-sets in a space X, is a co-normal lattice, see Lemma 1.4 in [5]. Hence, by Lemma 3.1.3(1), $Z(X)$ is a $DA$-lattice. This provides an example of a distributive co-normal lattice that is a $DA$-lattice but is not a $\perp$-lattice, see Corollary 3.1.10.

(2) Let $X$ be an infinite set equipped with the cofinite topology. Then the proper closed subsets of $X$ are precisely the finite subsets of $X$. Consider the lattice

$$\mathcal{C}(X)=\{F\subseteq X:F\text{ is finite}\}\cup\{X\}.$$

For every closed subset $A$ of $X$, we have

$$\bot(A)=\{F\in\mathcal{C}(X):F\cap A=\emptyset\}.$$

In particular, for closed subsets $A,B$ of $X$,

$$\bot(A)\cap\bot(B)=\bot(A\cup B).$$

We claim that $\mathcal{C}(X)$ is not a DA-lattice. Indeed, let $A,B\in\mathcal{C}(X)$ be nonempty disjoint finite subsets of $X$. Suppose that $A_{1}\in\bot(A)$ and $B_{1}\in\bot(B)$. Since $A_{1}$ and $B_{1}$ are finite, their union $A_{1}\cup B_{1}$ is finite. Because $X$ is infinite, there exists a nonempty finite subset $H\subseteq X$ such that $H\cap(A_{1}\cup B_{1})=\emptyset.$ Consequently, $H\in\bot(A_{1})\cap\bot(B_{1}),$ and hence $\bot(A_{1})\cap\bot(B_{1})\neq\{0\}.$ Therefore, $\mathcal{C}(X)$ does not satisfy the defining condition of a $DA$-lattice.

(3) Consider the following lattice L:

Then, it is easily verified that $L$ is not a co-normal lattice. On the other hand, we have $\bot(a)=\{b,0\}$ and $\bot(b)=\{a,0\}$. Thus, if we take $a_{1}=b$ and $b_{1}=a$, then we have $\bot(a_{1})\wedge\bot(b_{1})=\{0\}$, $a\in\bot(a_{1})$ and $b\in\bot(b_{1})$. Hence, $L$ is a $DA$-lattice. In fact, $L$ is a $\perp$-lattice.

Since, for every $a,b\in L$, we have $\bot(a\vee b)\subseteq\bot(a)\wedge\bot(b)$, it follows that every $\perp$-lattice is a quasi-complemented, see [6, Definition 5.1]. Moreover, if $L$ is a distributive lattice, then, $L$ is a $\perp$-lattice if and only if $L$ is a quasi-complemented lattice. However, the following example shows that these two notions are distinct in general.

###### Example 3.1.5.

Let $L$ be the following lattice.

Then, it is easy to see that $L$ is a quasi-complemented lattice. But, it is not a $\perp$-lattice. In fact, it is not a $DA$-lattice. For, we have $\bot(a)\wedge\bot(b)\neq 0$, for each $a,b\in L$.

###### Proposition 3.1.6.

For a $T_{1}$-space $X$, the following statements are equivalent.

- (1) The lattice $\mathcal{C}(X)$ is a $DA$-lattice.

- (2) $X$ is a normal space.

- (3) The lattice $\mathcal{C}(X)$ is a co-normal lattice.

###### Proof.

(1)$\Rightarrow$(2) Let $A$ and $B$ be two disjoint closed subsets of $X$. By hypothesis, there are two closed subsets $A_{1},B_{1}$ in $X$ such that $\bot(A_{1}\cup B_{1})=\bot(A_{1})\wedge\bot(B_{1})=0$, $A\in\bot(A_{1})$ and $B\in\bot(B_{1})$. We claim that $A_{1}\cup B_{1}=X$ and so we are done. To see it, let $A_{1}\cup B_{1}$ be a proper subset of $X$. Then, there exists $x\not\in A_{1}\cup B_{1}$. Thus, $x\not\in A_{1}$ and $x\not\in B_{1}$. That is $\{x\}\in\bot(A_{1})\cap\bot(B_{1})$, a contradiction.

(2)$\Rightarrow$(3) See [6, Proposition 4.4].

(3)$\Rightarrow$(1) This follows from Lemma 3.1.3. ∎

Recall that a *locally indiscrete* space is a topological space in which every open set is also a closed set. A discrete space is obviously locally indiscrete. A typical example of a nontrivial locally indiscrete space is $\mathrm{Min}(R)$ with the Zariski topology, where $R$ is a principal ideal ring, and, of course, $\mathrm{Min}(R)$ is the set of all minimal prime ideals of the ring $R$.

###### Proposition 3.1.7.

The following statements hold.

- (1) For every space $X$, the lattice $\mathcal{O}(X)$ ($\Omega(X)$) is a pseudocomplemented lattice and hence a $\perp$-lattice.

- (2) For a $T_{1}$-space, the lattice $\mathcal{C}(X)$ is a $\perp$-lattice if and only if $X$ is a locally indiscrete space.

###### Proof.

(1) Let $U$ be an open subset of $X$. Then, it is easy to see that $U^{*}=X\setminus\cl_{X}U=\overline{U}^{{}^{c}}\in\mathcal{O}(X)$. Hence, $\mathcal{O}(X)$ is a pseudocomplemented lattice.

(2) $\Rightarrow$ Let $A\in\mathcal{C}(X)$. By hypothesis, there exists a closed set $B$ such that $B\in\bot(A)$ (i.e., $B\cap A=\emptyset$) and $\bot(A\cup B)=\bot(A)\cap\bot(B)=\{0\}$. The last equality implies $A\cup B=X$. We also have $A\cap B=\emptyset$, hence $A=X\setminus B$ is open, i.e., $X$ is a locally indiscrete.

$\Leftarrow$ Let $A\in\mathcal{C}(X)$. By hypothesis, $A$ is open and hence $A^{c}$ is closed. We have $A^{c}\in\bot(A)$ and $\bot(A)\wedge\bot(A^{c})=\bot(A\cup A^{c})=\{0\}$. Hence, $\mathcal{C}(X)$ is a $\perp$-lattice. ∎

Consider a normal space which is not locally indiscrete (e.g., $\mathbb{R}$ with the standard topology). Propositions 3.1.6 and 3.1.7 show that $\mathcal{C}(X)$ is a co-normal lattice but is not a $\perp$-lattice.

###### Lemma 3.1.8.

Let $X$ be a topological space. Suppose $\mathcal{U}\subseteq\mathcal{O}(X)$ is a sublattice of $\mathcal{O}(X)$ and a base for the open sets of $X$ (respectively, $\mathcal{F}\subseteq\mathcal{C}(X)$ is a sublattice of $\mathcal{C}(X)$ such that $\mathcal{F}$ is a nhood-base for the open sets). Then the following statements hold:

- (1) For every $U\in\mathcal{U}$, we have $\bot(U)=\{0\}$ in $\mathcal{U}$ if and only if $\overline{U}=X$.

- (2) For every $F\in\mathcal{F}$, we have $\bot(F)=\{0\}$ in $\mathcal{F}$ if and only if $F=X$.

- (3) For every $U\in\mathcal{U}$, we have $\bot(\overline{U})=\{0\}$ in $\overline{\mathcal{U}}$ if and only if $\overline{U}=X$.

- (4) For every $F\in\mathcal{F}$, we have $\bot(F^{\circ})=\{0\}$ in $\mathcal{F}^{\circ}$ if and only if $\overline{F^{\circ}}=X$.

###### Proof.

(1) $(\Rightarrow)$ Suppose $U\in\mathcal{U}$ such that $\bot(U)=\{0\}$. Let $\emptyset\neq V\in\mathcal{O}(X)$. Since $\mathcal{U}$ is a base for the open sets, there exists $\emptyset\neq W\in\mathcal{U}$ such that $W\subseteq V$. As $W\notin\bot(U)$, we have $W\cap U=W\wedge U\neq\emptyset$. Hence every non-empty open set $V$ meets $U$, so $\overline{U}=X$.

$(\Leftarrow)$ Suppose $U\in\mathcal{U}$ such that $\overline{U}=X$. Then $V\cap U\neq\emptyset$ for every non-empty open set $V$. In particular, for every non-empty $W\in\mathcal{U}$, we have $W\cap U\neq\emptyset$. Hence $\bot(U)=\{0\}$ in $\mathcal{U}$.

(2) $(\Rightarrow)$ Suppose $F\in\mathcal{F}$ with $\bot(F)=\{0\}$. Assume, for a contradiction, that $X\setminus F\neq\emptyset$. Since $X\setminus F$ is a non-empty open set and $\mathcal{F}$ is a nhood base for the open sets, there exists $\emptyset\neq H\in\mathcal{F}$ such that $H\subseteq X\setminus F$. Thus, $H\cap F=\emptyset$, so $\emptyset\neq H\in\bot(F)$, contradicting $\bot(F)=\{0\}$. Therefore $F=X$.

$(\Leftarrow)$ If $F=X$, then clearly $\bot(F)=\{0\}$ in $\mathcal{F}$.

(3) $(\Rightarrow)$ Suppose $U\in\mathcal{U}$ such that $\bot(\overline{U})=\{0\}$ in $\overline{\mathcal{U}}$. Let $\emptyset\neq V\in\mathcal{O}(X)$. Since $\mathcal{U}$ is a base, there exists $\emptyset\neq W\in\mathcal{U}$ such that $W\subseteq V$. As $\overline{W}\notin\bot(\overline{U})$, we have $\overline{W}\wedge\overline{U}=\overline{W\cap U}\neq\emptyset$. Thus $\emptyset\neq W\cap U\subseteq V\cap U$. Hence every non-empty open set $V$ meets $U$, so $\overline{U}=X$.

$(\Leftarrow)$ Suppose $U\in\mathcal{U}$ such that $\overline{U}=X$. Let $\overline{V}\in\overline{\mathcal{U}}$ be non-empty, where $V\in\mathcal{U}$. Since $\overline{U}=X$ and $V$ is non-empty open, we have $U\cap V\neq\emptyset$, so $\overline{V}\wedge\overline{U}=\overline{V\cap U}\neq\emptyset$. Hence $\bot(\overline{U})=\{0\}$ in $\overline{\mathcal{U}}$.

(4) $(\Rightarrow)$ Suppose $F\in\mathcal{F}$ such that $\bot(F^{\circ})=\{0\}$ in $\mathcal{F}^{\circ}$. Let $\emptyset\neq V\in\mathcal{O}(X)$. Since $\mathcal{F}$ is a nhood base for open sets, there exists $H\in\mathcal{F}$ such that for $x\in V$, $x\in H^{\circ}\subseteq H\subseteq V$. As $H^{\circ}\notin\bot(F^{\circ})$, we have $H^{\circ}\cap F^{\circ}=H^{\circ}\wedge F^{\circ}\neq\emptyset$. Thus $H^{\circ}\cap F^{\circ}$ is a non-empty subset of $V\cap F^{\circ}$. Hence every non-empty open set meets $F^{\circ}$, so $\overline{F^{\circ}}=X$.

$(\Leftarrow)$ Suppose $F\in\mathcal{F}$ such that $\overline{F^{\circ}}=X$. Let $H\in\mathcal{F}$ be such that $H^{\circ}\neq\emptyset$. Since $\overline{F^{\circ}}=X$ and $H^{\circ}$ is a non-empty open set, we have $H^{\circ}\cap F^{\circ}\neq\emptyset$. Thus

$$H^{\circ}\wedge F^{\circ}=(H\cap F)^{\circ}=H^{\circ}\cap F^{\circ}\neq\emptyset.$$

Therefore $\bot(F^{\circ})=\{0\}$ in $\mathcal{F}^{\circ}$. ∎

###### Proposition 3.1.9.

Let $X$ be a topological space. Suppose $\mathcal{U}\subseteq\mathcal{O}(X)$ is a sublattice of $\mathcal{O}(X)$ and a base for the open sets of $X$ (respectively, $\mathcal{F}\subseteq\mathcal{C}(X)$ is a sublattice of $\mathcal{C}(X)$ such that $\mathcal{F}$ is a nhood base for the open sets). Then the following statements hold:

- (1) $\mathcal{U}$ is a $\perp$-lattice if and only if for every $U\in\mathcal{U}$, there exists $V\in\mathcal{U}$ such that $U\cap V=\emptyset$ and $\overline{U\cup V}=X$.

- (2) $\overline{\mathcal{U}}$ is a $\perp$-lattice if and only if $\overline{\mathcal{U}}$ is a Boolean lattice.

- (3) $\mathcal{F}$ is a $\perp$-lattice if and only if $\mathcal{F}$ is Boolean.

- (4) $\mathcal{F}^{\circ}$ is a $\perp$-lattice if and only if for every $F\in\mathcal{F}$, there exists $H\in\mathcal{F}$ such that $F^{\circ}\cap H^{\circ}=\emptyset$ and $\overline{(F\cup H)^{\circ}}=X$.

###### Proof.

(1) By Lemma 3.1.8, we have the following equivalences:

$$\displaystyle\mathcal{U}\text{ is a }\perp\text{-lattice} \displaystyle\Longleftrightarrow\forall U\in\mathcal{U},\;\exists V\in\bot(U)\text{ such that }\bot(U\cup V)=\bot(U)\cap\bot(V)=\{0\}$$

$$\displaystyle\Longleftrightarrow\forall U\in\mathcal{U},\;\exists V\in\mathcal{U}\text{ such that }U\cap V=U\wedge V=\emptyset\text{ and }\overline{U\cup V}=X.$$

The last equality follows from Lemma 3.1.8.

(2) By Lemma 3.1.8,

$$\displaystyle\overline{\mathcal{U}}\text{ is a }\perp\text{-lattice} \displaystyle\Longleftrightarrow\forall U\in\mathcal{U},\;\exists\overline{V}\in\bot(\overline{U})\text{ such that }~\bot(\overline{U\cup V})=\bot(\overline{U}\cup\overline{V})=\bot(U)\cap\bot(V)=\{0\}$$

$$\displaystyle\Longleftrightarrow\forall U\in\mathcal{U},\;\exists V\in\mathcal{U}\text{ such that }\overline{U}\cap\overline{V}=\overline{U}\wedge\overline{V}=\emptyset\text{ and }\overline{U\cup V}=X.$$

That is each $\overline{U}\in\overline{\mathcal{U}}$ has complemented. Hence, $\overline{\mathcal{U}}$ is a Boolean algebra.

(3) By Lemma 3.1.8, we have:

$$\displaystyle\mathcal{F}\text{ is a }\perp\text{-lattice} \displaystyle\Longleftrightarrow\forall F\in\mathcal{F},\;\exists H\in\bot(F)\text{ such that }\bot(F\cup H)=\bot(F)\wedge\bot(H)=\{0\}$$

$$\displaystyle\Longleftrightarrow\forall F\in\mathcal{F},\;\exists H\in\mathcal{F}\text{ such that }F\cap H=F\wedge H=\emptyset\text{ and }F\cup H=X.$$

That is, every element of $\mathcal{F}$ is complemented. Hence $\mathcal{F}$ is Boolean.

(4) By Lemma 3.1.8, we have:

$$\displaystyle\mathcal{F}^{\circ}\text{ is a }\perp\text{-lattice} \displaystyle\Longleftrightarrow\forall F\in\mathcal{F},\;\exists H\in\mathcal{F}\text{ with }H^{\circ}\in\bot(F^{\circ})\text{ such that }\bot((F\cup H)^{\circ})=\bot(F^{\circ})\cap\bot(H^{\circ})=\{0\}$$

$$\displaystyle\Longleftrightarrow\forall F\in\mathcal{F},\;\exists H\in\mathcal{F}\text{ such that }F^{\circ}\cap H^{\circ}=F^{\circ}\wedge H^{\circ}=\emptyset\text{ and }\overline{(F\cup H)^{\circ}}=X.$$

This completes the proof. ∎

###### Corollary 3.1.10.

[16, Proposition 3.7] The lattice $Z(X)$ is a $\perp$-lattice if and only if $X$ is $P$-space.

###### Proof.

This follows from Proposition 3.1.9(3) and this fact that $X$ is a $P$-space if and only if every zero-set is open, see [7, 4J]. ∎

###### Proposition 3.1.11.

For a completely regular Hausdorff space $X$, the following statements are equivalent.

- (1) The lattice ${\rm Coz}(X)$ is a $\perp$-lattice.

- (2) The space $X$ is a cozero-complemented space.

- (3) The lattice $Z^{\circ}(X)$ is a $\perp$-lattice.

- (4) The lattice $\overline{{\rm Coz}(X)}$ is a $\perp$-lattice.

###### Proof.

(1)$\Leftrightarrow$(2) This follows from Proposition 3.1.9(1).

(2)$\Leftrightarrow$(3) This follows from Proposition 3.1.9(4).

(2)$\Leftrightarrow$(4) This follows from Proposition 3.1.9(2). ∎

## 4. Duality for $DA$-lattices and $\perp$-lattices

Recall that for $a\in L$, $\top(a)=\{x\in L:x\vee a=1\}$. It is easy to see that $\top(a)$ is a filter on $L$. For each $a\in L$, we have $\top(\bot(a))=\{1\}~\text{and}~\bot(\top(a))=\{0\}$.

### 4.1. DDA lattice, $\top$-lattice and their applications

###### Definition 4.1.1.

A lattice $L$ is called a *dual $DA$-lattice* (briefly, a *$DDA$-lattice*) if for each $a,b\in L$ with $a\vee b=1$, there exist elements $a_{1},b_{1}\in L$ such that $\top(a_{1})\wedge\top(b_{1})=\{1\}$ and $a\vee a_{1}=b\vee b_{1}=1$.

###### Definition 4.1.2.

A lattice $L$ is called a $\top$-lattice if for each $a\in L$, there exists $b\in\top(a)$ such that $\top^{2}(a)=\top(b)$.

By Lemma 2.2.2, it is easy to see that a lattice $L$ is a $\top$-lattice if and only if for each $a\in L$, there exists $b\in\top(a)$ such that $\top(a)\cap\top(b)=\{1\}$. Trivially, $L$ is a $DA$-lattice if and only if $L^{op}$ is a $DDA$-lattice. Also, $L$ is $\perp$-lattice if and only if $L^{op}$ is a $\top$-lattice. Using these facts and Lemma 3.1.3 to obtain the next results.

###### Lemma 4.1.3.

The following statements hold.

- (1) Every normal lattice is a $DDA$-lattice.

- (2) Every $\top$-lattice is a $DDA$-lattice.

- (3) Every co-dense lattice is a $\top$-lattice and hence a $DDA$-lattice.

- (4) Every Boolean algebra is a $\top$-lattice and hence a $DDA$-lattice.

###### Example 4.1.4.

(1) Since the lattice $Z(X)$ is co-normal, by Proposition 2.2.3, the lattice ${\rm Coz}(X)$ is normal and hence is a $DDA$-lattice.

(2) Using the dual of item (3) of Example 3.1.4, we obtain a distributive lattice $L$ that is not normal, whereas $L$ is a $\top$-lattice and hence a $DDA$-lattice.

###### Proposition 4.1.5.

For a $T_{1}$-space $X$, the following statements hold.

- (1) $\mathcal{O}(X)$ is a $DDA$-lattice.

- (2) $X$ is a normal lattice.

- (3) $\mathcal{O}(X)$ is a normal lattice.

The following result follows from Propositions 3.1.7 and 3.1.11.

###### Proposition 4.1.6.

The following statements hold.

- (1) For a $T_{1}$-space $X$, the lattice $\mathcal{O}(X)$ is a $\top$-lattice if and only if $X$ is a locally indiscrete space.

- (2) For any space $X$, the lattice $\mathcal{C}(X)$ is a $\top$-lattice and hence is a $DDA$-lattice.

- (3) For a completely regular space $X$, the lattice $Z(X)$ is a $\top$-lattice if and only if $X$ is a cozero-complemented lattice.

We now apply the lattice properties $DA$ and $DDA$ to obtain a characterization of the class of $WCF$-spaces.

###### Theorem 4.1.7.

For a completely regular Hausdorff space $X$, the following statements are equivalent.

- (1) The space $X$ is a $WCF$-space.

- (2) The lattice ${\rm Coz}(X)$ is a $DA$-lattice.

- (3) The lattice $\overline{{\rm Coz}(X)}$ is a $DA$-lattice.

- (4) The lattice $Z(X)$ is a $DDA$-lattice.

- (5) The lattice $Z^{\circ}(X)$ is a $DDA$-lattice.

###### Proof.

(1)$\Rightarrow$(2) Let $A,B\in{\rm Coz}(X)$ with $A\cap B=\emptyset$. Then, by hypothesis, there exist $Z_{1},Z_{2}\in Z(X)$ such that

$$A\subseteq Z_{1},~B\subseteq Z_{2}~\text{and}~Z_{1}^{\circ}\cap Z_{2}^{\circ}=\emptyset.$$

The last equality says that $\overline{X\setminus(Z_{1}\cap Z_{2})}=X$. Set $U=X\setminus(Z_{1}\cap Z_{2})$, by Lemma 3.1.8, we have,

$$\bot((X\setminus Z_{1})\vee(X\setminus Z_{2}))=\bot(U)=\emptyset.$$

Hence, ${\rm Coz}(X)$ is a $DA$-lattice.

(2)$\Rightarrow$(3) Let $\overline{{\rm Coz}(f)},\overline{{\rm Coz}(g)}\in\overline{{\rm Coz}(X)}$ such that $\overline{{\rm Coz}(fg)}=\overline{{\rm Coz}(f)}\wedge\overline{{\rm Coz}(g)}=\emptyset$. Then, we have

$${\rm Coz}(f)\wedge{\rm Coz}(g)={\rm Coz}(f)\cap{\rm Coz}(g)={\rm Coz}(fg)=\emptyset.$$

By hypothesis, there are ${\rm Coz}(f_{1}),{\rm Coz}(g_{1})\in{\rm Coz}(X)$ such that

$$\bot({\rm Coz}(f_{1})\cup{\rm Coz}(g_{1}))=\{\emptyset\}~\text{and}~{\rm Coz}(ff_{1})={\rm Coz}(f)\wedge{\rm Coz}(f_{1})={\rm Coz}(g)\wedge{\rm Coz}(g_{1})={\rm Coz}(gg_{1})=\emptyset.$$

This together with Lemma 3.1.8, implies

$$\overline{{\rm Coz}(f_{1})}\cup\overline{{\rm Coz}(g_{1})}=(\overline{{\rm Coz}(f_{1})\cup{\rm Coz}(g_{1})}=X~~,~~\overline{{\rm Coz}(f)}\wedge\overline{{\rm Coz}(f_{1})}=\overline{{\rm Coz}(ff_{1})}=\emptyset~~,\text{and}$$

$$\overline{{\rm Coz}(g)}\wedge\overline{{\rm Coz}(g_{1})}=\overline{{\rm Coz}(gg_{1})}=\emptyset.$$

Therefore, $\overline{{\rm Coz}(X)}$ is a $DA$-lattice.

(3)$\Rightarrow$(1) Let ${\rm Coz}(f)$ and ${\rm Coz}(g)$ be two disjoint cozero-sets in $X$. Then,

$$\overline{{\rm Coz}(f)}\wedge\overline{{\rm Coz}(g)}={\rm Coz}(f)\cap{\rm Coz}(g)=\overline{{\rm Coz}(fg)}=\emptyset.$$

Since $\overline{{\rm Coz}(X)}$ is a $DA$-lattice, there exist $\overline{{\rm Coz}(f_{1})},\overline{{\rm Coz}(g_{1})}\in\overline{{\rm Coz}(X)}$ such that

$$\bot(\overline{{\rm Coz}(f_{1})}\vee\overline{{\rm Coz}(g_{1})})=\bot(\overline{{\rm Coz}(f_{1})}\cup\overline{{\rm Coz}(g_{1})})=\{\emptyset\}~\text{and}~\overline{{\rm Coz}(ff_{1})}=$$

$$\overline{{\rm Coz}(f)}\wedge\overline{{\rm Coz}(f_{1})}=\overline{{\rm Coz}(g)}\wedge\overline{{\rm Coz}(g_{1})}=\overline{{\rm Coz}(gg_{1})}=\emptyset.$$

By Lemma 3.1.8, it follows that $\overline{{\rm Coz}(f_{1})}\cup\overline{{\rm Coz}(g_{1})}=X$ and ${\rm Coz}(ff_{1})={\rm Coz}(gg_{1})=\emptyset$. Hence, $\overline{{\rm Coz}(f_{1})}\cup\overline{{\rm Coz}(g_{1})}=X$ and ${\rm Coz}(f)\cap{\rm Coz}(f_{1})={\rm Coz}(g)\cap{\rm Coz}(g_{1})=\emptyset$. This implies

$${\rm Coz}(f)\subseteq Z(f_{1}),~{\rm Coz}(g)\subseteq Z(g_{1})~\text{and}~Z^{\circ}(f_{1})\cap Z^{\circ}(g_{1})=\emptyset.$$

Therefore, $X$ is a $WCF$-space.

(2)$\Leftrightarrow$(4) It is easy to see that the lattices $(Z(X),\subseteq)$ and ${\rm Coz}(X)^{op}$ are isomorphic and we have the lattice ${\rm Coz}(X)$ is $DA$ if and only if the lattice ${\rm Coz}(X)^{op}$ is $DDA$, so we are done.

(3)$\Leftrightarrow$(5) It is easy to see that the lattices $(Z^{\circ}(X),\subseteq)$ and $\overline{{\rm Coz}(X)}^{op}$ are isomorphic and we have $\overline{{\rm Coz}(X)}$ is $DA$ if and only if the lattice $\overline{{\rm Coz}(X)}^{op}$ is $DDA$, this completes the proof.

∎

###### Example 4.1.8.

(1) Let $X$ be a non-$WCF$-space (e.g., see [3, Example 3.9] ). Then, $Z(X)$ is not a $DDA$-lattice, by Theorem 4.1.7.

(2) It is proved in [15] that $Z(X)$ is a normal lattice if and only if $X$ is an $F$-space. Now, consider a $WCF$-space which is not an $F$-space (e.g., [3, Example 3.9]). Then, $Z(X)$ is a $DDA$-space which is not a normal lattice.

### 4.2. Lattice properties and Zariski topology

In this subsection all rings are commutative and with identity. We use $\Spec(R),\Max(R)~\text{and}~\Min(R)$ for the spaces of prime ideals, maximal ideals and minimal prime ideals of $R$, respectively with the $hull$-$kernel$ topology. For a subset $S$ of $R$, let $h(S)=\{P\in\Spec(R):S\subseteq P\}$. If $S=\{a\}$, then we use $h(a)$. The set $\{h(a):a\in R\}$ forms a base for closed sets in $\Spec(R)$. $\Max(R)$ and $\Min(R)$ are subspaces of $\Spec(R)$, and we use $h_{M}(S)$ and $h_{m}(S)$ instead of $h(S)\cap\Max(R)$ and $h(S)\cap\Min(R)$, respectively. The lattice of ideals of a ring $R$ is denoted by $Id(R)$. A reduced ring $R$ is a ring in which for $a\in R$, $a^{2}=0$ implies $a=0$. Evidently, $R$ is a reduced ring if and only if for each $I\in Id(R)$, $I\cap\Ann(I)=0$. Whenever $R$ is a reduced ring, $\operatorname{Id}(R)$ is a pseudocomplemented lattice and, consequently, a $\perp$-lattice. Indeed, the reducedness hypothesis implies that for each $I\in\operatorname{Id}(R)$, we have $I\cap\operatorname{Ann}(I)=0$. Moreover, for any $J\in\operatorname{Id}(R)$ with $J\cap I=0$, we have $J\subseteq\operatorname{Ann}(I)$; hence $I^{*}=\operatorname{Ann}(I)$. This shows that $\operatorname{Id}(R)$ is a pseudocomplemented lattice. However, the converse is not true. For instance, consider $R=\mathbb{Z}_{4}$. Clearly, $\operatorname{Id}(R)$ is a pseudocomplemented lattice, whereas $R$ is not reduced.

###### Theorem 4.2.1.

Let $R$ be a reduced ring. Then, the following statements are equivalent.

- (1) The lattice $Id(R)$ is a co-normal lattice.

- (2) The space $\Min(R)$ is extremally disconnected.

- (3) The space $\Spec(R)$ is extremally disconnected.

###### Proof.

(1)$\Rightarrow$(2) Let $U$ and $V$ be two disjoint open sets in $\Min(R)$. Then, there are two ideals $I,J$ of $R$ such that $U=h_{m}^{c}(I)$ and $V=h_{m}^{c}(J)$ and $h_{m}^{c}(I)\cap h_{m}^{c}(J)=\emptyset$. This implies $h_{m}^{c}(IJ)=\emptyset$. Since $R$ is a reduced ring, it follows that $I\cap J=IJ=0$. By hypothesis, there are two ideals $I_{1},J_{1}$ of $R$ such that

$$I_{1}\vee J_{1}=I_{1}+J_{1}=R~\text{and}~I\cap I_{1}=J\cap J_{1}=0.$$

This implies

$$h_{m}(I_{1})\cap h_{m}(J_{1})=h_{m}(I_{1}+J_{1})=\emptyset~\text{and}~h_{m}^{c}(I)\cap h_{m}^{c}(I_{1})=h_{m}^{c}(J)\cap h_{m}^{c}(J_{1})=\emptyset.$$

Hence,

$$U=h_{m}^{c}(I)\subseteq h_{m}(I_{1})~\text{and}~V=h_{m}^{c}(J)\subseteq h_{m}(J_{1})~\text{and}~h_{m}(I_{1})\cap h_{m}(J_{1})=h_{m}(I_{1}+J_{1})=\emptyset.$$

Therefore, $\cl(U)\cap\cl(V)=\emptyset$. By [7, 1H], $\Min(R)$ is an extremally disconnected space.

(2)$\Rightarrow$(3) Let $I,J\in Id(R)$ with $I\cap J=0$. Then,

$$h_{m}^{c}(I)\cap h_{m}^{c}(J)=h_{m}^{c}(I\cap J)=\emptyset.$$

By hypothesis and [7, 1H], we have $\cl(h_{m}^{c}(I))\cap\cl(h_{m}^{c}(J)=\emptyset$. On the other hand, there are two ideals $I_{1},J_{1}$ of $R$ such that

$$\cl(h_{m}^{c}(I))=h_{m}(I_{1})~\text{and}~\cl(h_{m}^{c}(J))=h_{m}(J_{1}).$$

Thus, we have

$$h_{m}(I_{1}+J_{1})=h_{m}(I_{1})\cap h_{m}(J_{1})=\emptyset,$$

and

$$h_{m}(I\cap I_{1})=h_{m}(I_{1})\cup h_{m}(I)=\Min(R)=h_{m}(J)\cup h_{m}(J_{1})=h_{m}(J\cap J_{1}).$$

This implies $I_{1}+J_{1}=R$ and $I\cap I_{1}=J\cap J_{1}=0$. Hence,

$$I_{1}\subseteq\Ann(I),~J_{1}\subseteq\Ann(J)~\text{and}~I_{1}+J_{1}=R.$$

Therefore, $\Ann(I)+\Ann(J)=R$. By [4, Theorem 2.14], $\Spec(R)$ is extremally disconnected.

(3)$\Rightarrow$(1) Let $I,J\in Id(R)$ with $I\cap J=0$. By hypothesis and [4, Theorem 2.14], $\Ann(I)+\Ann(J)=R$. Put $I_{1}=\Ann(I)$ and $J_{1}=\Ann(J)$. So, we are done. ∎

By [4, Theorem 2.14], $C(X)$ is a Baer ring if and only if $\Spec(C(X))$ is extremally disconnected space. It also is well-known that $C(X)$ is Baer ring if and only if $X$ is an extremally disconnected space (Theorem 2.12 in [19]). Hence, by Theorem 4.2.1, $Id(C(X))$ is a co-normal lattice if and only if $X$ is an extremally disconnected space. On the other hand, we have seen that $Id(R)$ for any reduced ring $R$ is a $DA$-lattice. If we consider a non-extremally disconnected space $X$ (e.g., the real number with the standard topology), then $Id(C(X))$ is a $DA$-lattice which is not a co-normal lattice. We need the following easy lemma in the sequel.

###### Lemma 4.2.2.

For $I\in Id(R)$, $\top(I)=\{R\}$ in the lattice $Id(R)$ if and only if $I\subseteq J(R)$, where $J(R)=\bigcap\Max(R)$ is the radical Jacobson of the ring $R$.

###### Theorem 4.2.3.

For a ring $R$, the lattice $Id(R)$ is a $DDA$-lattice if and only if the space $\Max(R)$ is a normal ($T_{4}$) space.

###### Proof.

$(\Rightarrow)$ It is enough to show that $\Max(R)$ is Hausdorff, since $\Max(R)$ is compact. Let $M_{1},M_{2}\in\Max(R)$ with $M_{1}\neq M_{2}$. Then $M_{1}\vee M_{2}=M_{1}+M_{2}=R$. Since $Id(R)$ is a $DDA$-lattice, there exist $I_{1},J_{1}\in Id(R)$ such that

$$\top(I_{1}\cap J_{1})=\top(I_{1})\cap\top(J_{1})=\{R\}$$

and

$$M_{1}+I_{1}=M_{2}+J_{1}=R.$$

By Lemma 4.2.2,

$$\top(I_{1}\cap J_{1})=\{R\}\quad\Longrightarrow\quad I_{1}\cap J_{1}\subseteq J(R).$$

Consequently,

$$h_{M}(I_{1}\cap J_{1})=\Max(R).$$

Since

$$h_{M}(I_{1}\cap J_{1})=h_{M}(I_{1})\cup h_{M}(J_{1}),$$

we obtain

$$h_{M}^{c}(I_{1})\cap h_{M}^{c}(J_{1})=\emptyset.$$

Moreover, $M_{1}+I_{1}=R$ and $M_{2}+J_{1}=R$ imply

$$M_{1}\notin h_{M}(I_{1})\qquad\text{and}\qquad M_{2}\notin h_{M}(J_{1}).$$

Hence

$$M_{1}\in h_{M}^{c}(I_{1}),\qquad M_{2}\in h_{M}^{c}(J_{1}),$$

where $h_{M}^{c}(I_{1})$ and $h_{M}^{c}(J_{1})$ are disjoint open neighborhoods of $M_{1}$ and $M_{2}$, respectively. Thus $\Max(R)$ is Hausdorff. Since $\Max(R)$ is compact, it is normal.

$(\Leftarrow)$ Let $I,J\in Id(R)$ satisfy $I+J=I\vee J=R$. Then,

$$h_{M}(I)\cap h_{M}(J)=h_{M}(I+J)=h_{M}(R)=\emptyset.$$

Thus $h_{M}(I)$ and $h_{M}(J)$ are disjoint closed subsets of $\Max(R)$. Since $\Max(R)$ is normal, there exist disjoint open subsets $U,V$ of $\Max(R)$ such that

$$h_{M}(I)\subseteq U,\qquad\text{and}\qquad h_{M}(J)\subseteq V.$$

By the definition of the topology on $\Max(R)$, there exist $I_{1},J_{1}\in Id(R)$ such that

$$U=h_{M}^{c}(I_{1}),\qquad V=h_{M}^{c}(J_{1}).$$

Therefore,

$$h_{M}(I)\subseteq h_{M}^{c}(I_{1}),\qquad h_{M}(J)\subseteq h_{M}^{c}(J_{1}).$$

Since $U\cap V=\emptyset$, we have

$$h_{M}^{c}(I_{1})\cap h_{M}^{c}(J_{1})=\emptyset.$$

Hence

$$h_{M}(I_{1}\cap J_{1})=h_{M}(I_{1})\cup h_{M}(J_{1})=\Max(R),$$

and consequently

$$I_{1}\cap J_{1}\subseteq J(R).$$

By Lemma 4.2.2, it follows that

$$\top(I_{1}\cap J_{1})=\{R\}.$$

Furthermore,

$$h_{M}(I+I_{1})=h_{M}(I)\cap h_{M}(I_{1})=\emptyset,$$

because $h_{M}(I)\subseteq h_{M}^{c}(I_{1})$. Thus $I+I_{1}=R$. Similarly,

$$h_{M}(J+J_{1})=h_{M}(J)\cap h_{M}(J_{1})=\emptyset,$$

and hence $J+J_{1}=R$. Therefore, for every $I,J\in Id(R)$ with $I\vee J=R$, there exist $I_{1},J_{1}\in Id(R)$ such that

$$\top(I_{1})\cap\top(J_{1})=\{R\}~\text{and}~I\vee I_{1}=J\vee J_{1}=R.$$

Thus $Id(R)$ is a $DDA$-lattice. ∎

Our next goal is to characterize the $DDA$-lattice property for a distributive lattice $L$. We first recall the spectrum topology. For a distributive lattice $L$, the set $\operatorname{Pt}(I(L))$ of points of $I(L)$ consists of the proper prime ideals of $L$; that is, ideals $I\subsetneq L$ such that $x\wedge y\in I$ implies $x\in I$ or $y\in I$. The *spectrum* of $L$, denoted by $\Spec L$, is the space whose underlying set is the collection of all proper prime ideals of $L$, equipped with the *hull-kernel* topology — also called the *spectral* or *Jacobson* topology — in which the open sets are

$$h^{c}(I)=\{P\in\Spec L:P\not\supseteq I\},$$

(see [2] and [12]). In fact, the family $\{h(a):a\in L\}$, where $h(a)=\{P\in\Spec L:a\in P\}$, forms a base for the closed sets of this space. The space $\Max L$ is a subspace of $\Spec L$, and its closed base elements are of the form $h_{M}(a)=h(a)\cap\Max L$.

If $L$ is a normal lattice, then $\Max L$ is a Hausdorff space, by Theorem 2.3.3. However, the converse is not true in general. We will see that this fact is equivalent to $L$ being a $DDA$-lattice. First, we need the following lemma.

###### Lemma 4.2.4.

For $a\in L$, we have $\top(a)=\{1\}$ if and only if $h_{M}^{c}(a)=\emptyset$ in $\Max L$.

###### Proof.

($\Rightarrow$). If $h_{M}^{c}(a)\neq\emptyset$, then there exists $M\in\Max L$ such that $a\not\in M$. Thus, the ideal generated by $M\cup\{a\}$ properly contains $M$ and so is whole of the $L$. Hence, there exists $b\in M$ such that $1=a\vee b$. That is $b\neq 1\in\top(a)$, a contradiction.

($\Leftarrow$). Suppose that $\top(a)\neq\{1\}$. Thus, there exists $b\neq 1\in L$ such that $a\vee b=1$. Let $M\in\Max(L)$ be such $b\in M$. Clearly, $a\notin M$ and so $h_{M}^{c}(a)\neq\emptyset$. ∎

###### Theorem 4.2.5.

A bounded distributive lattice $L$ is a $DDA$-lattice if and only if $\Max L$ is a Hausdorff space (equivalently, a normal space).

###### Proof.

$(\Rightarrow)$ Let $M_{1},M_{2}\in\Max L$ with $M_{1}\neq M_{2}$. Choose $a\in M_{1}\setminus M_{2}$. Since $M_{2}$ is a maximal ideal, the ideal generated by $M_{2}\cup\{a\}$ is equal to $L$. Hence, there exists $b\in M_{2}$ such that

$$a\vee b=1.$$

Since $L$ is a $DDA$-lattice, there exist $a_{1},b_{1}\in L$ such that

$$\top(a_{1}\wedge b_{1})=\top(a_{1})\cap\top(b_{1})=\{1\}~\text{and}~a\vee a_{1}=b\vee b_{1}=1.$$

By Lemma 4.2.4,

$$h_{M}^{c}(a_{1}\wedge b_{1})=\emptyset.$$

Since

$$h_{M}^{c}(a_{1}\wedge b_{1})=h_{M}^{c}(a_{1})\cap h_{M}^{c}(b_{1}),$$

we obtain

$$h_{M}^{c}(a_{1})\cap h_{M}^{c}(b_{1})=\emptyset.$$

Furthermore, since $a\vee a_{1}=1$ and $b\vee b_{1}=1$,

$$h_{M}(a)\subseteq h_{M}^{c}(a_{1})\qquad\text{and}\qquad h_{M}(b)\subseteq h_{M}^{c}(b_{1}).$$

Since $a\in M_{1}$ and $b\in M_{2}$, we have

$$M_{1}\in h_{M}(a)\subseteq h_{M}^{c}(a_{1})~\text{and}~M_{2}\in h_{M}(b)\subseteq h_{M}^{c}(b_{1}).$$

Thus, $h_{M}^{c}(a_{1})$ and $h_{M}^{c}(b_{1})$ are disjoint open neighborhoods of $M_{1}$ and $M_{2}$, respectively. Therefore, $\Max L$ is Hausdorff. Since $\Max L$ is a compact $T_{1}$-space, it follows that $\Max L$ is normal.

$(\Leftarrow)$ Suppose that $\Max L$ is normal. Let $a,b\in L$ satisfy $a\vee b=1$. Then

$$h_{M}(a)\cap h_{M}(b)=h_{M}(a\vee b)=h_{M}(1)=\emptyset.$$

Thus, $h_{M}(a)$ and $h_{M}(b)$ are disjoint closed subsets of $\Max L$. By normality, there exist disjoint open subsets $U,V$ of $\Max L$ such that

$$h_{M}(a)\subseteq U\qquad\text{and}\qquad h_{M}(b)\subseteq V.$$

Hence, there exist ideals $I,J$ of $L$ such that

$$U=h_{M}^{c}(I),\qquad V=h_{M}^{c}(J).$$

Consequently,

$$h_{M}(a)\subseteq h_{M}^{c}(I),\qquad h_{M}(b)\subseteq h_{M}^{c}(J),$$

and

$$h_{M}^{c}(I)\cap h_{M}^{c}(J)=\emptyset.$$

Therefore,

$$h_{M}^{c}(I\cap J)=h_{M}^{c}(I)\cap h_{M}^{c}(J)=\emptyset,$$

and so $I\cap J=0$. By Lemma 4.2.4, it follows that $I\cap J=0$.

Since $\Max L$ is compact and $h_{M}(a)\subseteq h_{M}^{c}(I)=\bigcup_{x\in I}h_{M}^{c}(x)$, there exist $a_{1},\ldots,a_{n}\in I$ such that

$$h_{M}(a)\subseteq h_{M}^{c}(a_{1})\cup\cdots\cup h_{M}^{c}(a_{n})=h_{M}^{c}(a_{1}\wedge\cdots\wedge a_{n}).$$

Put

$$a_{0}=a_{1}\wedge a_{2}\wedge...\wedge a_{n}\in I.$$

Then

$$h_{M}(a)\subseteq h_{M}^{c}(a_{0}).$$

Similarly, there exists $b_{0}\in J$ such that

$$h_{M}(b)\subseteq h_{M}^{c}(b_{0}).$$

Thus,

$$h_{M}(a\vee a_{0})=h_{M}(a)\cap h_{M}(a_{0})=\emptyset,$$

and hence $a\vee a_{0}=1$. Similarly, $b\vee b_{0}=1$. Moreover, since $a_{0}\in I$, $b_{0}\in J$, and $I\cap J=\{0\}$, we have $a_{0}\wedge b_{0}=0$. Therefore,

$$\top(a_{0}\wedge b_{0})=1,~\text{and}~a\vee a_{0}=b\vee b_{0}=1.$$

Hence $L$ is a $DDA$-lattice. ∎

## 5. A New lattice from a lattice L

Let $L$ be a bounded lattice. In this section, especially in the first subsection, we focus our main attention on the lattice $L^{\bot}=\{a^{\bot}:~a\in L\}=\{\bot(a):~a\in L\}$.

### 5.1. The lattice $L^{\perp}$

###### Proposition 5.1.1.

Let $L$ be a lattice and let $L^{\perp}=\{\bot(a):a\in L\}$. Then the following statements hold:

- (1) $L^{\perp}$, with the natural order, is a lattice with the following operations:

  $$\bot(a)\vee_{L^{\perp}}\bot(b)=\bot(a\wedge b)\quad\text{and}\quad\bot(a)\wedge_{L^{\perp}}\bot(b)=\bot(a\vee b)$$

  for all $a,b\in L$.

- (2) If $L$ is distributive, then for all $a,b\in L$,

  $$\bot(a)\vee_{L^{\perp}}\bot(b)=\bot(a\wedge b)\quad\text{and}\quad\bot(a)\wedge_{L^{\perp}}\bot(b)=\bot(a)\cap\bot(b)=\bot(a\vee b).$$

- (3) If $L$ is distributive, then $L^{\perp}$ is a distributive lattice.

###### Proof.

(1) We have

$$\bot(a)\subseteq\bot(a\wedge b)\quad\text{and}\quad\bot(b)\subseteq\bot(a\wedge b).$$

Now suppose $\bot(a)\subseteq\bot(x)$ and $\bot(b)\subseteq\bot(x)$ for some $x\in L$. We claim that $\bot(a\wedge b)\subseteq\bot(x)$. To prove this, let $r\in\bot(a\wedge b)$. Then $r\wedge(a\wedge b)=0$. Hence, $(r\wedge b)\wedge a=0$, so $r\wedge b\in\bot(a)\subseteq\bot(x)$. So, $r\wedge b\wedge x=0$. This implies $(r\wedge x)\wedge b=0$, so $r\wedge x\in\bot(b)\subseteq\bot(x)$. Therefore, $r\wedge x=(r\wedge x)\wedge x=0$, which means $r\in\bot(x)$. Thus $\bot(a\wedge b)\subseteq\bot(x)$, proving that $\bot(a)\vee_{L^{\perp}}\bot(b)=\bot(a\wedge b)$. The proof for the meet operation is similar.

(2) It remains only to show that $\bot(a)\cap\bot(b)=\bot(a\vee b)$. The inclusion $\bot(a\vee b)\subseteq\bot(a)\cap\bot(b)$ is clear. Conversely, suppose $x\in\bot(a)\cap\bot(b)$. Then $x\wedge a=0$ and $x\wedge b=0$. By distributivity,

$$x\wedge(a\vee b)=(x\wedge a)\vee(x\wedge b)=0\vee 0=0.$$

Thus $x\in\bot(a\vee b)$. Hence $\bot(a)\cap\bot(b)\subseteq\bot(a\vee b)$, and so equality holds.

(3) Assume $\bot(a),\bot(b),\bot(c)\in L^{\perp}$. Then, using the operations established in (1) and (2), we have

$$\displaystyle\bot(a)\wedge_{L^{\perp}}(\bot(b)\vee_{L^{\perp}}\bot(c)) \displaystyle=\bot(a)\wedge_{L^{\perp}}\bot(b\wedge c)$$

$$\displaystyle=\bot(a\vee(b\wedge c))$$

$$\displaystyle=\bot((a\vee b)\wedge(a\vee c))$$

$$\displaystyle=\bot(a\vee b)\vee_{L^{\perp}}\bot(a\vee c)$$

$$\displaystyle=(\bot(a)\wedge_{L^{\perp}}\bot(b))\vee_{L^{\perp}}(\bot(a)\wedge_{L^{\perp}}\bot(c)).$$

Hence $L^{\perp}$ is distributive. ∎

###### Remark 5.1.2.

Note that if $L^{\perp}$ is distributive, then $L$ is not necessarily distributive. For example, let $L=N_{5}=\{0,a,b,c,1\}$, where $0<a<b<1$, $0<c<1$ and $a$ and $b$ are not comparable to $c$. Then

$$L^{\perp}=\{\bot(0),\bot(c),\bot(b),\bot(1)\}=\{\{0\},\{0,c\},\{0,a,b,1\},\{0,a,b,c,1\}\}\cong M_{2},$$

which is distributive, whereas $L$ is not.

###### Proposition 5.1.3.

For a distributive lattice $L$, the following statements are equivalent.

- (1) The lattice $L^{\perp}$ is a sublattice of $I(L)$

- (2) For each $a,b\in L$, we have $\bot(a)\vee\bot(b)=\bot(a\wedge b)$.

- (3) The lattice $L$ is a co-normal lattice.

###### Proof.

For equivalency of (2) and (3) see Theorem 2.3.3. Trivially (2) implies (1). To prove that (1) implies (2), it is enough to show that $\bot(a\wedge b)\subseteq\bot(a)\vee\bot(b)$. Since, the inequality $\bot(a)\vee\bot(b)\subseteq\bot(a\wedge b)=\bot(a)\vee_{L^{\perp}}\bot(b)$ always holds. By hypothesis, $\bot(a)\vee\bot(b)\in L^{\perp}$ and it is containing both $\bot(a)$ and $\bot(b)$. Thus,

$$\bot(a)\vee_{L^{\perp}}\bot(b)=\bot(a\wedge b)\subseteq\bot(a)\vee\bot(b),$$

so we are done. ∎

###### Theorem 5.1.4.

Let $L$ be a distributive lattice.

- (1) If $L$ is a co-normal lattice, then $L^{\perp}$ is a normal lattice.

- (2) $\top(\bot(a))=\{\bot(b):b\in\bot(a)\}$ in $L^{\perp}$, for every $a\in L$.

- (3) $L$ is a $DA$-lattice if and only if $L^{\perp}$ is a $DDA$-lattice.

- (4) $L$ is a quasi-complemented lattice ($\perp$-lattice) if and only if $L^{\perp}$ is a $\top$-lattice.

###### Proof.

(1) Let $L$ be a co-normal lattice and let $\bot(a),\bot(b)\in L^{\perp}$ with $\bot(a)\vee_{L^{\perp}}\bot(b)=1_{L^{\perp}}=L$. Then $\bot(a\wedge b)=1_{L^{\perp}}=L$, which implies $a\wedge b=0$. By hypothesis, there exist $a_{1},b_{1}\in L$ such that $a_{1}\vee b_{1}=1$ and $a\wedge a_{1}=b\wedge b_{1}=0$. Thus we have

$$\bot(a_{1})\wedge\bot(b_{1})=\bot(a_{1}\vee b_{1})=\bot(1)=\{0\},$$

and

$$\bot(a)\vee_{L^{\perp}}\bot(a_{1})=\bot(a\wedge a_{1})=\bot(0)=L=1_{L^{\perp}},$$

and similarly,

$$\bot(b)\vee_{L^{\perp}}\bot(b_{1})=\bot(b\wedge b_{1})=\bot(0)=L=1_{L^{\perp}}.$$

Hence $L^{\perp}$ is a normal lattice.

(2) Suppose $a\in L$. Then clearly

$$\top(\bot(a))=\{\bot(b):L=\bot(b)\vee_{L^{\perp}}\bot(a)=\bot(b\wedge a)\}=\{\bot(b):b\wedge a=0\}=\{\bot(b):b\in\bot(a)\}.$$

(3) First, assume $L$ is a $DA$-lattice and $\bot(a),\bot(b)\in L^{\perp}$ with $\bot(a)\vee_{L^{\perp}}\bot(b)=L=1_{L^{\perp}}$. Then $\bot(a\wedge b)=L$, and so $a\wedge b=0$. By hypothesis, there exist $a_{1},b_{1}\in L$ such that

$$\bot(a_{1})\wedge\bot(b_{1})=\bot(a_{1}\vee b_{1})=\{0\}$$

and

$$a\wedge a_{1}=b\wedge b_{1}=0.$$

Thus we have

$$\bot(a)\vee_{L^{\perp}}\bot(a_{1})=\bot(a\wedge a_{1})=\bot(0)=L$$

and

$$\bot(b)\vee_{L^{\perp}}\bot(b_{1})=\bot(b\wedge b_{1})=\bot(0)=L.$$

Now let $\bot(x)\in\top(\bot(a_{1}))\cap\top(\bot(b_{1}))$. Then, by part (2), $x\in\bot(a_{1})\cap\bot(b_{1})=\{0\}$, and so $\bot(x)=L$. This implies

$$\top(\bot(a_{1}))\cap\top(\bot(b_{1}))=L=1_{L^{\perp}}.$$

Conversely, let $a\wedge b=0$ in $L$. Then

$$\bot(a)\vee_{L^{\perp}}\bot(b)=\bot(a\wedge b)=\bot(0)=L=1_{L^{\perp}}.$$

By hypothesis, there exist $\bot(a_{1}),\bot(b_{1})\in L^{\perp}$ such that

$$\top(\bot(a_{1}))\cap\top(\bot(b_{1}))=\{1_{L^{\perp}}\},$$

$$\bot(a\wedge a_{1})=\bot(a)\vee_{L^{\perp}}\bot(a_{1})=L=1_{L^{\perp}},$$

and

$$\bot(b\wedge b_{1})=\bot(b)\vee_{L^{\perp}}\bot(b_{1})=L=1_{L^{\perp}}.$$

Thus $a\wedge a_{1}=b\wedge b_{1}=0$. Now let $x\in\bot(a_{1})\cap\bot(b_{1})$. Then, by part (2), $\bot(x)\in\top(\bot(a_{1}))\cap\top(\bot(b_{1}))=\{1_{L^{\perp}}\}$. Hence $\bot(x)=1_{L^{\perp}}=L$, which implies $x=0$. Therefore,

$$\bot(a_{1})\wedge\bot(b_{1})=\{0\}.$$

(4) Using part (2), for every $a,b\in L$, we have $b\in\bot(a)$ if and only if $\bot(b)\in\top(\bot(a))$. Moreover, for every $a,b\in L$, we can write

$$\bot(a)\cap\bot(b)=\{0\}\Longleftrightarrow\top(\bot(a))\cap\top(\bot(b))=\top(\bot(a)\cap\bot(b))=\{0\}^{\top}=L=1_{L^{\perp}}.$$

Therefore, we are done. ∎

The skeleton of a pseudocomplemented lattice $L$, $\text{Skel}L=\{a^{*}:a\in L\}$, was defined in [9, Theorem 100]. It was proved that the ordering of $L$ orders $\text{Skel}L$ and makes it as the Boolean lattice as the follows:

$$\text{For}~a,b\in L,a^{*}\wedge b^{*}=(a\vee b)^{*}~\text{and}~a^{*}\vee_{\text{Skel}L}b^{*}=(a\wedge b)^{*}.$$

For simplicity, we will use the symbol “$L^{*}$” instead of the symbol “$\text{Skel}L$” from now on.

###### Theorem 5.1.5.

The following statements hold.

- (1) If $L$ is a pseudocomplemented lattice, then $L^{\perp}$ and $L^{*}$ are two isomorphic lattices and so $L^{\perp}$ is a Boolean lattice.

- (2) If $L$ is a Boolean algebra, then $L^{\perp}$ is too.

###### Proof.

(1) Define $\phi:L^{\perp}\longrightarrow L^{*}$ by $\phi(\bot(a))=a^{*}$. We claim that $\phi$ is a lattice isomorphism. First assume $\bot(a)=\bot(b)$ for some $a,b\in L$. Then, clearly, $a^{*}=\max(\bot(a))=\max(\bot(a))=b^{*}$. This shows that $\phi$ is a well-defined map. Trivially, $\phi$ is an onto map. To see $\phi$ is one-one, assume $\phi(\bot(a))=\phi(\bot(b))$ for some $a,b\in L$. Then $a^{*}=b^{*}$. This implies $\bot(a)={\downarrow}a^{*}={\downarrow}b^{*}=\bot(b)$. It is enough to show $\phi$ preserves finite joint and finite meet. Consider $\bot(a)$ and $\bot(b)$ in $L^{\perp}$. Then, we have

$$\phi(\bot(a)\wedge\bot(b))=\phi(\bot(a\vee b))=(a\vee b)^{*}=a^{*}\wedge b^{*}=\phi(\bot(a))\wedge\phi(\bot(b)),~\text{and}$$

$$\phi(\bot(a)\vee_{L^{\perp}}\bot(b))=\phi(\bot(a\wedge b))=(a\wedge b)^{*}=a^{*}\vee_{L^{*}}b^{*}=\phi(\bot(a))\vee_{L^{*}}\phi(\bot(b)).$$

Therefore, two lattices are isomorphic and hence $L^{\perp}$ is a Boolean algebra.

(2) This follows from (1). ∎

The converse of the theorem above Part (2) need not be true. It is easy to see that a lattice $L$ is a dense lattice if and only if $L^{\perp}=\{0,1\}$. Now, let $L$ be a dense lattice which is not a Boolean algebra (e.g., Example 4.1.4(2)). Then, $L^{\perp}$ is a Boolean algebra.

###### Remark 5.1.6.

Let $L_{1}$ and $L_{2}$ be lattices. Recall that a function $f:L_{1}\to L_{2}$ is said to be a *dual homomorphism* if for every $a,b\in L_{1}$,

$$f(a\vee b)=f(a)\wedge f(b)\quad\text{and}\quad f(a\wedge b)=f(a)\vee f(b).$$

If $f:L_{1}\to L_{2}$ is a lattice epimorphism (respectively, a dual lattice epimorphism), then $\theta_{f}$ is a congruence on $L_{1}$, and the map $g:L_{1}/\theta_{f}\to L_{2}$ defined by $g([a]_{\theta_{f}})=f(a)$ is an isomorphism (respectively, a dual isomorphism).

Now consider the map $\phi:L\to L^{\perp}$ defined by $\phi(a)=\bot(a)$, and the map $\varphi:L\to L^{\top}$ defined by $\varphi(a)=\top(a)$. It is easy to see that $\phi$ is a dual lattice epimorphism, while $\varphi$ is a lattice epimorphism. Therefore,

$$L^{\perp}\cong L^{\mathrm{op}}/\theta_{\phi}\quad\text{and}\quad L^{\top}\cong L/\theta_{\varphi}.$$

### 5.2. The lattice of annihilator ideals of a distributive lattice

We denote by $\mathcal{A}(L)$ the set of all annihilator ideals of a lattice $L$. It is well-known that $\mathcal{A}(L)=\{\bot(I):I\in I(L)\}=\{I^{*}:I\in I(L)\}=\text{\\ }{Skel}~I(L)$, partially ordered with the inclusion, is a lattice with the following operations:

$$\bot(I)\wedge\bot(J)=\bot(I)\cap\bot(J)=\bot(I\vee J)~\text{and}~\bot(I)\vee_{\mathcal{A}}\bot(J)=\bot(I\cap J).$$

Indeed, we have $\mathcal{A}(L)=(I(L))^{\perp}$. So, $\mathcal{A}(L)$ is the $\perp$ of the lattice $I(L)$. Hence, by Theorem 5.1.5, $\mathcal{A}(L)$ is a Boolean algebra. The following result follows from Proposition 5.1.3.

###### Lemma 5.2.1.

For a distributive lattice $L$ the following statements are equivalent.

- (1) $\mathcal{A}(L)$ is a sublattice of the lattice $I(L)$.

- (2) $I(L)$ is a co-normal lattice.

- (3) For each $I,J\in I(L)$, $\bot(\bot(I)\wedge\bot(J))=\perp^{2}(I)\vee\perp^{2}(J)$.

###### Proposition 5.2.2.

For a distributive lattice $L$ the following statements hold.

- (1) The lattice $L^{\perp}$ is a sublattice of the lattice $\mathcal{A}(L)$.

- (2) The lattice $\mathcal{A}(L)$ is a quotient of the lattice $I(L)^{op}$.

###### Proof.

(1) Since for each $a\in L$, we have $\bot(a)=\bot(\downarrow a)$, it follows that $L^{\perp}\subseteq\mathcal{A}(L)$. Now, assume $a,b\in L$. Then,

$$\bot(a)\vee_{\mathcal{A}}\bot(b)=\bot(\downarrow a)\vee_{\mathcal{A}}\bot(\downarrow b)=\bot(\downarrow a\wedge\downarrow b)=\bot(\downarrow(a\wedge b))=\bot(a\wedge b)\in L^{\perp},~\text{and}$$

$$\bot(a)\wedge\bot(b)=\bot(\downarrow a)\wedge\bot(\downarrow b)=\bot(\downarrow a\vee\downarrow b)=\bot(\downarrow(a\vee b))=\bot(a\vee b)\in L^{\perp}.$$

Thus $L^{\perp}$ is closed under the operations of $\mathcal{A}(L)$, and hence is a sublattice.

(2) Since $\mathcal{A}(L)=(I(L))^{\perp}$, it follows from Remark 5.1.6 that $\mathcal{A}(L)$ is a quotient of $I(L)^{op}$. ∎

###### Lemma 5.2.3.

Let $\phi:L_{1}\longrightarrow L_{2}$ be a lattice isomorphism, $a\in L_{1}$ and $I\in I(L_{1})$. Then, the following statements hold.

- (1) $\phi(\bot(I))=\bot(\phi(I))$.

- (2) $\phi(\bot(a))=\bot(\phi(a))$.

###### Proof.

The proof is straightforward. ∎

###### Theorem 5.2.4.

Let $\phi:L_{1}\to L_{2}$ be a lattice isomorphism. Then the following statements hold:

- (1) The map $\phi^{\perp}:L_{1}^{\perp}\to L_{2}^{\perp}$ defined by $\phi^{\bot}(\bot(x))=\bot(\phi(x))$ is a lattice isomorphism. Hence, $L_{1}^{\perp}$ and $L_{2}^{\perp}$ are isomorphic.

- (2) $\mathcal{A}(L_{1})$ and $\mathcal{A}(L_{2})$ are isomorphic.

- (3) If $\perp_{L_{1}}:L_{1}\to L_{1}^{\perp}$ and $\perp_{L_{2}}:L_{2}\to L_{2}^{\perp}$ are defined by $\perp_{L_{1}}(x)=\bot(x)$ and $\perp_{L_{2}}(x)=\bot(x)$, respectively, then the following diagram is commutative.

###### Proof.

(1) Let $\bot(x),\bot(y)\in L_{1}^{\perp}$ with $\bot(x)=\bot(y)$. By Lemma 5.2.3, $\bot(x)=\bot(y)$ implies $\bot(\phi(x))=\bot(\phi(y))$. Hence $\phi^{\bot}(\bot(x))=\phi^{\bot}(\bot(y))$, so $\phi^{\perp}$ is well-defined. We claim that $\phi^{\perp}$ is a lattice isomorphism.

Since $\phi$ is injective, it follows that $\phi^{\perp}$ is injective. To see that $\phi^{\perp}$ is surjective, let $\bot(b)\in L_{2}^{\perp}$ be arbitrary. Since $\phi$ is surjective, there exists $a\in L_{1}$ such that $\phi(a)=b$. Then $\phi^{\bot}(\bot(a))=\bot(\phi(a))=\bot(b)$. Thus $\phi^{\perp}$ is surjective.

Now let $\bot(a),\bot(b)\in L_{1}^{\perp}$. By Lemma 5.2.3, we have

$$\phi^{\bot}(\bot(a)\wedge\bot(b))=\phi^{\bot}(\bot(a\vee b))=\bot(\phi(a\vee b))=\bot(\phi(a)\vee\phi(b))=\bot(\phi(a))\wedge\bot(\phi(b))=\phi^{\bot}(\bot(a))\wedge\phi^{\bot}(\bot(b)),$$

and

$$\phi^{\bot}(\bot(a)\vee\bot(b))=\phi^{\bot}(\bot(a\wedge b))=\bot(\phi(a\wedge b))=\bot(\phi(a)\wedge\phi(b))=\bot(\phi(a))\vee\bot(\phi(b))=\phi^{\bot}(\bot(a))\vee\phi^{\bot}(\bot(b)).$$

Therefore $\phi^{\perp}$ preserves both operations, and hence is a lattice isomorphism.

(2) Since $L_{1}$ and $L_{2}$ are isomorphic, their ideal lattices $I(L_{1})$ and $I(L_{2})$ are also isomorphic. Applying part (1) to these isomorphic lattices, we obtain that

$$\mathcal{A}(L_{1})=(I(L_{1}))^{\perp}\quad\text{and}\quad\mathcal{A}(L_{2})=(I(L_{2}))^{\perp}$$

are isomorphic.

(3) It suffices to show that $\perp_{L_{2}}\circ\phi=\phi^{\perp}\circ\perp_{L_{1}}$. Let $a\in L_{1}$. Then

$$(\perp_{L_{2}}\circ\phi)(a)=\perp_{L_{2}}(\phi(a))=\bot(\phi(a))=\phi^{\bot}(\bot(a))=\phi^{\bot}(\perp_{L_{1}}(a))=(\phi^{\perp}\circ\perp_{L_{1}})(a).$$

Hence the diagram commutes. ∎

Let $X$ and $Y$ be homeomorphic spaces. Then $C(X)$ and $C(Y)$ are isomorphic rings. Furthermore, by [5, Theorem 4.4] and [17, Theorem 4.3], the lattices $Z(X)$ and $Z(Y)$, as well as $Z^{\circ}(X)$ and $Z^{\circ}(Y)$, are isomorphic. Consequently, by the preceding theorem, we obtain the following result.

###### Corollary 5.2.5.

Let $X$ and $Y$ be two homeomorphic spaces. Then,

- (1) Two lattices $Z(X)^{\perp}$ (resp., $Z^{\circ}(X)^{\perp}$) and $Z(Y)^{\perp}$ (resp., $Z^{\circ}(X)^{\perp}$) are isomorphic.

- (2) Two lattices $\mathcal{A}(Z(X))$ (resp., $\mathcal{A}(Z^{\circ}(X))$) and $\mathcal{A}(Z(Y))$ (resp., $\mathcal{A}(Z^{\circ}(Y)$) are isomorphic.

This observation might suggest that a lattice $L$ has property $\mathcal{P}$ if and only if $L^{\perp}$ has the dual counterpart of $\mathcal{P}$. Nevertheless, the following example shows that this is not true in general.

###### Example 5.2.6.

It is well-known that $X$ is a normal space if and only if $\mathcal{C}(X)$ is a co-normal lattice, see [6, Proposition 4.4]. Also, by [15, Corollary 4.1.3], $X$ is a normal lattice if and only if $I(\mathcal{C}(X))$ is a normal lattice. Now, let $X$ be a non-normal space (e.g., the Moore plane, see [20, 15.3.b]). Then, the lattice $L=\mathcal{C}(X)$ and also the lattice $I(L)$ are not co-normal lattices. However, by Proposition 5.2.2, $\mathcal{A}(L)=I(L)^{\perp}$ is a Boolean algebra and hence, it is a normal lattice. This shows that the reverse of the Theorem 5.1.4 need not be true.
