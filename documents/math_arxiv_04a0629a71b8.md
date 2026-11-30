---
url: https://arxiv.org/abs/2611.14490v1
published: 2026-11-10T18:48:42+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Automatic Continuity for projective clone homomorphisms

We show that every projective clone homomorphism from a closed function clone containing the automorphism group of a countable homogeneous Ramsey structure $\Delta$ in a finite relational language is uniformly continuous. This answers, for such structures, open questions previously raised by Barto, Bodirsky, Marimon, Pongrácz, and the second author in multiple papers (see [8], [21], [4]). Consequently, the polymorphism clone of a first-order reduct $\Gamma$ of $\Delta$ admits a projective clone homomorphism if and only if $\Gamma$ primitively positively interprets all finite structures; in other words, the ability of $\Gamma$ to do so is characterised by the absence of non-trivial identities in its polymorphism clone, i.e., a purely algebraic condition.

## 1. Introduction

A central achievement of the algebraic approach to constraint satisfaction is that computational complexity can be governed by algebraic identities. For finite templates, this principle culminated in the CSP dichotomy theorem ([15], [25]). Over infinite domains, the connection between algebra and computation involves an additional ingredient: topology. This paper addresses a basic question at this interface. When a constraint language can express every finite constraint satisfaction problem by a primitive positive interpretation, is this expressive power already determined by the identities of its polymorphisms?

### 1.1. Primitive positive interpretations and CSPs

A *constraint satisfaction problem* asks whether a finite collection of local requirements can be satisfied simultaneously. Formally, fix a relational structure $\Gamma$ in a finite relational language. The problem $\CSP(\Gamma)$ takes as input a finite structure in the same language and asks whether it admits a homomorphism to $\Gamma$. Equivalently, the input is a conjunction of atomic formulas, and the task is to find an assignment satisfying them in $\Gamma$. For example, choosing the complete graph $K_{3}$ as the template gives graph 3-colourability. Varying the template changes the available constraints and, with them, the complexity of the problem.

To compare templates, one needs a way to express the constraints of one within another. *Primitive positive interpretations* provide such a mechanism. A primitive positive (pp) formula is an existentially quantified conjunction of atomic formulas. A pp-interpretation represents one structure inside a finite power of another: its domain is a quotient of a pp-definable set, and both equality on the quotient and the basic relations have pp-definable preimages. If $\Gamma$ pp-interprets $\Lambda$, then $\CSP(\Lambda)$ reduces to $\CSP(\Gamma)$ in polynomial time, by replacing variables with tuples and constraints with their defining formulas. This principle is fundamental to the algebraic approach of Bulatov, Jeavons, and Krokhin [16]. A template that pp-interprets all finite structures therefore provides a uniform means of expressing every finite-domain CSP, and its own CSP is NP-hard.

For finite templates, this expressive power identifies precisely the hard side of the algebraic dichotomy. Feder and Vardi conjectured that every finite-domain CSP is in P or NP-complete [17]. The algebraic approach connects this complexity distinction to *polymorphisms*: operations preserving all relations of the template, or equivalently homomorphisms $\Gamma^{k}\to\Gamma$, for $k\geqslant 1$. These operations form a clone $\Pol(\Gamma)$, containing the projections and closed under composition. After passing to a core and adding all unary singleton relations, one may assume that this clone is idempotent, meaning that $f(x,\ldots,x)=x$ for every polymorphism $f$. This normalisation preserves the CSP up to polynomial-time equivalence [16]. In this setting, the algebraic dichotomy conjecture of Bulatov, Jeavons, and Krokhin predicts NP-completeness when the template pp-interprets all finite structures, and polynomial-time solvability otherwise [16]. The independent proofs of Bulatov and Zhuk established this classification and settled the Feder–Vardi conjecture [15, 25].

The decisive point is that the interpretation condition has a purely algebraic description. Write $\mathcal{P}$ for the clone of projections on a two-element set. A finite structure $\Gamma$ pp-interprets all finite structures if and only if there is a clone homomorphism $\Pol(\Gamma)\to\mathcal{P}$, that is, a map preserving arities, projections, and composition [16, 10]. Such a map is called *projective*. Its existence means that the polymorphisms satisfy no non-trivial identities: every finite system of identities they satisfy can also be satisfied by projections.

For infinite templates, countable $\omega$-categorical structures offer a setting in which much of this programme remains possible. Their automorphism groups have only finitely many orbits on tuples of each fixed length, providing a form of finiteness despite the infinite domain. The Bodirsky–Pinsker dichotomy conjecture concerns finite-signature first-order reducts of finitely bounded homogeneous structures. Here homogeneity means that every isomorphism between finite substructures extends to an automorphism, and finite boundedness means that the finite substructures are characterised by finitely many forbidden induced substructures. The conjecture predicts NP-completeness when the model-complete core, expanded by finitely many constants, pp-interprets all finite structures, and membership in P otherwise [8, Conjecture 1.2].

An exact interpretation criterion is already available more generally. For every countable $\omega$-categorical structure $\Gamma$, *Topological Birkhoff* [10] gives that $\Gamma$ pp-interprets all finite structures if and only if $\Pol(\Gamma)$ admits a continuous projective clone homomorphism.

The topology is that of pointwise convergence on operations, with the domain discrete. Continuity requires the image of an operation to be determined locally by finitely many of its values. For finite domains this requirement is automatic; for infinite domains it is an additional condition. Whether it is needed for the existence of a projective homomorphism is an open question for general countable $\omega$-categorical structures [8, 21]. Removing it would recover the same purely algebraic criterion for parameter-free pp-interpretability that holds over finite domains.

### 1.2. Variants of the question

The importance of this criterion has led to several closely related questions. Their answers show why the precise form of the original problem matters.

First, one can allow parameters in interpretations. For countable $\omega$-categorical model-complete cores, Barto and Pinsker proved in *Topology is irrelevant* that an algebraic characterisation is then possible [4]. More precisely, some expansion by finitely many constants has a polymorphism clone admitting a projective homomorphism if and only if some such expansion admits a continuous one; the two tuples of constants need not coincide. Equivalently, the structure pp-interprets all finite structures with parameters if and only if its polymorphism clone has no pseudo-Siggers operation, that is, no operations $s$ of arity six and $\alpha,\beta$ of arity one satisfying

$$\alpha s(x,y,x,z,y,z)=\beta s(y,x,z,x,z,y).$$

Naming constants thus yields a purely algebraic criterion, but does not settle the question for interpretations in the original structure without parameters.

Second, one can enlarge the allowed reductions to *pp-constructions*, which also permit homomorphic equivalence. For countable $\omega$-categorical structures, pp-constructibility of all finite structures corresponds to the existence of a uniformly continuous *minion homomorphism* to $\mathcal{P}$ [2]. Such a map preserves arities and minors—permuting or identifying variables and adding dummy variables—without having to preserve arbitrary composition. Here topology cannot be omitted in general: *Topology is relevant* constructs an $\omega$-categorical structure whose polymorphism clone admits a minion homomorphism to $\mathcal{P}$ but no uniformly continuous one [6]. However, the example lies outside the class of reducts of finitely bounded homogeneous structures, and hence outside the scope of the Bodirsky–Pinsker conjecture.

These results leave the original question which appears in [8], [4], and again in the recent guide to topological reconstruction [21], unresolved: for projective clone homomorphisms, with no constants added, does existence imply continuous existence? Its persistence reflects the gap between the algebraic information carried by identities and the finite descriptions required for pp-interpretations.

### 1.3. The mathematical appeal of automatic continuity

The same gap has a classical universal-algebraic formulation. Let $\mathbb{A}_{\Gamma}$ have one fundamental operation for every member of $\Pol(\Gamma)$. A projective clone homomorphism exists precisely when the variety $\mathrm{HSP}(\mathbb{A}_{\Gamma})$ contains a two-element algebra, in this same signature, all of whose fundamental operations are projections [5, 8]. For countable $\omega$-categorical $\Gamma$, a continuous projective homomorphism exists precisely when such an algebra belongs to $\mathrm{HSP}_{\mathrm{fin}}(\mathbb{A}_{\Gamma})$ [10]. The latter consists of homomorphic images of subalgebras of finite powers, and is the pseudovariety generated by $\mathbb{A}_{\Gamma}$. Thus our question asks whether the existence of a two-element projection algebra in the generated variety already forces the existence of one in the generated pseudovariety. Viewed this way, it concerns the passage from arbitrary powers to finite powers, connecting CSP theory to questions about algebraic representation that long predate it.

Topology enters model theory through a similar connection with interpretations. By the theorem of Ahlbrandt and Ziegler, the topological automorphism group of a countably infinite $\omega$-categorical structure determines it up to first-order bi-interpretability [1]. Topological polymorphism clones play the corresponding role for pp-bi-interpretability [10]. This motivates the broader study of when the abstract algebraic structure already determines the relevant topological information; see [7, 21].

For the problem at hand, a particularly strong answer would be *automatic continuity with respect to $\mathcal{P}$*: every projective clone homomorphism is continuous. This asks more than the existence of one continuous homomorphism whenever an abstract one exists. In general, the stronger statement is false. Bodirsky, Pinsker, and Pongrácz exhibited an $\omega$-categorical structure, first-order definable in a Cherlin–Hrushovski structure, whose polymorphism clone has a discontinuous projective homomorphism [8].

The construction has a group-theoretic counterpart. The automorphism group of the Cherlin–Hrushovski structure has a continuous quotient $(\mathbb{Z}/2\mathbb{Z})^{\mathbb{N}}$ [24]; a non-principal ultrafilter yields a discontinuous homomorphism from this product to $\mathbb{Z}/2\mathbb{Z}$. At the clone level, an ultrafilter similarly selects argument positions from operations on two-element quotients. This is a common construction mechanism, rather than an extension of the group homomorphism: a projective clone homomorphism necessarily sends every unary operation to the identity. However, the counterexample does not rule out automatic continuity for templates in the Bodirsky–Pinsker class. It does show that an affirmative result must use more than $\omega$-categoricity alone.

### 1.4. Our contribution

We settle the question of whether the existence of a clone homomorphism implies the existence of a continuous one in a strong fashion under the additional assumption of the Ramsey property: we provide automatic continuity when the template admits a homogeneous Ramsey expansion in a finite relational language. Notably, we don’t require finite boundedness.

The Ramsey hypothesis connects the theorem to an established approach to infinite-domain CSPs. Ramsey expansions allow arbitrary polymorphisms to be studied through *canonical* operations, whose behaviour is controlled by the orbits of tuples. Besides their role in analysing CSP templates, these methods underlie the decidability results for pp-definability in [9] and for pp-bi-interpretability in [18]. They also interact well with the passage to cores: Mottet and the second author proved that the existence of an $\omega$-categorical homogeneous Ramsey expansion is preserved by taking the model-complete core, with finite boundedness preserved when present [22]. We remark, that the Ramsey property is a standard additional assumption when dealing with structures in the scope of the Bodirsky-Pinsker conjecture and that the known classifications projects classify reducts of structures that have the Ramsey property. Moreover, it is an open question whether all countable homogeneous structures in a finite relational language admit a homogeneous Ramsey expansion in a finite relational language (cf. [9, 12, 23, 22]). If this question is answered positively, our result provides automatic continuity for all structures in the scope of the Bodirsky-Pinsker conjecture (and more).

###### Theorem 1.

Let $\Delta$ be a countable homogeneous Ramsey structure in a finite relational language and $\mathcal{D}$ a closed function clone containing $\Aut(\Delta)$. Then every projective clone homomorphism $\xi\colon\mathcal{D}\to\mathcal{P}$ is uniformly continuous.
In particular, the polymorphism clone of every first-order reduct of $\Delta$ has automatic continuity with respect to $\mathcal{P}$.

For closed function clones containing $\Aut(\Delta)$, Theorem 1 answers [8, Questions 1.3 and 2.1], the question in [4, Sec. 6.1] and the first part of [21, Question 7.2] positively, and it shows that for structures first-order definable in such a $\Delta$, discontinuous projective clone homomorphisms do not exist, which concerns the last part of [21, Question 7.2].

The key notion of our proof is *cognacy*: two operations in $\Pol(\Gamma)$ are cognate if, up to local equality modulo $\Aut(\Delta)$, they arise from a common operation by composing with elements of $\overline{\Aut(\Delta)}$ from the inside. Projective clone homomorphisms cannot distinguish cognate operations. Using compactness of $\Pol(\Gamma)$ modulo local equality modulo $\Aut(\Delta)$ and the canonisation theorem for extremely amenable groups [11], we show that every operation in $\Pol(\Gamma)$ is cognate with a canonical one, and that cognacy with a given canonical function is already witnessed on a finite set. Together with the well-known fact that the restriction of any projective clone homomorphism of $\Pol(\Gamma)$ to its canonical functions is automatically continuous, this yields continuity of the entire homomorphism. It is well-known that uniform continuity then follows from compactness.

We obtain the following corollary. The equivalence of the primed items was shown in [5] and the equivalence of the non-primed items in [10]. Theorem 1 establishes the equivalence of the primed and non-primed items.

###### Corollary 1.1.

Let $\Gamma$ be a first-order reduct of a structure $\Delta$ as in Theorem 1, and let $\mathfrak{A}_{\Gamma}$ be the algebra on the domain of $\Gamma$ whose operations are the members of $\Pol(\Gamma)$. Then the following are equivalent.

- (i) $\Pol(\Gamma)$ has a uniformly continuous projective clone homomorphism.

- (i’) $\Pol(\Gamma)$ has a projective clone homomorphism.

- (ii) The pseudovariety generated by $\mathfrak{A}_{\Gamma}$ contains a two-element algebra all of whose operations are projections.

- (ii’) The variety generated by $\mathfrak{A}_{\Gamma}$ contains a two-element algebra all of whose operations are projections.

- (iii) $\Gamma$ primitively positively interprets all finite structures.

In particular, Corollary 1.1 provides a purely algebraic characterisation of when a structure pp-interprets all finite structures for structures in the scope of the Bodirsky-Pinsker conjecture with the Ramsey property.

### 1.5. Organisation of the paper

Section 2 recalls the necessary notions. Section 3 recalls local equality modulo a permutation group, following [11], and Section 4 introduces the notion of cognacy. In Section 5 we show that every operation is cognate with some canonical one, using the extreme amenability of $\Aut(\Delta)$. The main theorem and its corollary are proved in Section 6.

## 2. Preliminaries

We only recall the notions used in this paper and refer to [19] for model theory, to [8, 2] for function clones and their topology, and to [14] for uniform spaces.

*Permutation groups and structures.* Any permutation group $G\curvearrowright D$ acts componentwise on $D^{m}$, and $G\curvearrowright D$ is *oligomorphic* if this action has only finitely many orbits for every $m\geqslant 1$. We write $\overline{G}\subseteq D^{D}$ for the closure of $G$ in the space of all functions of $D^{D}$ (not just bijections) with respect to the topology of pointwise convergence; $\overline{G}$ is a monoid of injections.
A relational structure $\Delta$ is *homogeneous* if every isomorphism between finite substructures of $\Delta$ extends to an automorphism of $\Delta$. If $\Delta$ is homogeneous in a finite relational language, then $\Aut(\Delta)$ is oligomorphic, since the orbit of a tuple is determined by its quantifier-free type; hence $\Delta$ is $\omega$-categorical by the theorem of Engeler, Ryll-Nardzewski and Svenonius [19]. A *first-order reduct* of $\Delta$ is a structure on the same domain all of whose relations are first-order definable in $\Delta$ without parameters; its automorphism group contains $\Aut(\Delta)$.
The *age* of $\Delta$ is the class of finite structures that embed into $\Delta$. It has the *Ramsey property* if for all $A,B$ in the age there is some $C$ in the age such that for every colouring of the embeddings $A\to C$ with two colours there exists an embedding $e\colon B\to C$ such that all embeddings $e\circ a$, where $a\colon A\to B$ is an embedding, have the same colour. We call $\Delta$ *Ramsey* if its age has the Ramsey property. By the Kechris–Pestov–Todorčević correspondence [20], a countable homogeneous structure is Ramsey if and only if its automorphism group is extremely amenable; see also [11, Sec. 1].

*Function clones and topology.* A *function clone* $\mathcal{C}$ on $D$ is a set of finitary operations on $D$ which is closed under composition and contains all projections $\pi_{i}^{k}$; we write $\mathcal{C}^{(k)}$ for its $k$-ary part. The *polymorphism clone* $\Pol(\Gamma)$ of a structure $\Gamma$ consists of all finitary operations preserving all relations of $\Gamma$. We equip $D^{D^{k}}$ with the topology of pointwise convergence, i.e. the product topology where $D$ is discrete, and the set of all finitary operations on $D$ with the corresponding sum topology. A function clone is *closed* if it is closed in this space; the closed function clones are precisely the polymorphism clones [13, Cor. 6.1.6]. In particular, if $\Gamma$ is a first-order reduct of $\Delta$, then $\Pol(\Gamma)$ is a closed function clone containing $\Aut(\Delta)$.
Analogously, $D$ carries the discrete uniformity, $D^{D^{k}}$ the corresponding product uniformity, whose basic entourages are the sets $\{(f,g)\mid f|_{F}=g|_{F}\}$ for finite $F\subseteq D^{k}$, and the set of all finitary operations the corresponding sum uniformity.

*Clone homomorphisms.* A *clone homomorphism* $\xi\colon\mathcal{C}\to\mathcal{B}$ between function clones preserves arities, sends each projection $\pi_{i}^{k}$ to $\pi_{i}^{k}$, and preserves composition. We write $\mathcal{P}$ for the clone of projections on $\{0,1\}$, which is finite in each arity and discrete. Clone homomorphisms to $\mathcal{P}$ are called *projective*; every projective clone homomorphism sends all unary operations to $\pi_{1}^{1}$. Since $\mathcal{P}$ is discrete, an arity-preserving map $\xi\colon\mathcal{C}\to\mathcal{P}$ is

- *continuous* if and only if for every $f\in\mathcal{C}^{(k)}$ there is a finite $F\subseteq D^{k}$ such that $\xi(g)=\xi(f)$ for all $g\in\mathcal{C}^{(k)}$ with $g|_{F}=f|_{F}$, and

- *uniformly continuous* if and only if for every $k\geqslant 1$ there is a finite $F\subseteq D^{k}$ such that $\xi(f)=\xi(g)$ for all $f,g\in\mathcal{C}^{(k)}$ with $f|_{F}=g|_{F}$.

If $D$ is finite, every such map is uniformly continuous; hence we may and do assume that $D$ is countably infinite.

###### Fact 2.1 ([10], see [8, Prop. 1.1]).

Let $\Gamma$ be a countable $\omega$-categorical structure. Then $\Pol(\Gamma)$ has a continuous projective clone homomorphism if and only if $\Gamma$ primitively positively interprets all finite structures.

## 3. Equality modulo a Permutation Group

This section provides a setting that unifies the various compactness arguments throughout the paper. The notion of equality modulo a permutation group goes back to [10], and we present it in the form of [11, Sec. 2].

###### Definition 3.1.

Let $G\curvearrowright Y$ be a permutation group, and $f,g\in Y^{X}$ for some set $X$. We say that $f$ locally equals $g$ modulo $G$, and write $f\approx_{G}g$, if for every finite $F\subseteq X$ there exist $\alpha_{1},\alpha_{2}\in G$ such that $\alpha_{1}\circ f|_{F}=\alpha_{2}\circ g|_{F}$.
We say that $f$ equals $g$ globally modulo $\overline{G}$, where $\overline{G}\subseteq Y^{Y}$ denotes the closure of $G$ in the topology of pointwise convergence, if there exist $e_{1},e_{2}\in\overline{G}$ with $e_{1}\circ f=e_{2}\circ g$.

###### Remark.

Since every element of $\overline{G}$ agrees with some element of $G$ on any given finite set, global equality modulo $\overline{G}$ implies local equality modulo $G$. Conversely, by Lemma 3.3 below, local equality modulo $G$ implies global equality modulo $\overline{G}$ whenever $G$ is oligomorphic and $X,Y$ are countable.
Also, notice that local equality modulo $G$ is an equivalence relation, since $G$ is a group. For the same reason, $f\approx_{G}g$ holds if and only if for every finite $F\subseteq X$ there exists some $\alpha\in G$ with $\alpha\circ f|_{F}=g|_{F}$, i.e. if and only if $g$ lies in the closure of $\{\alpha\circ f\mid\alpha\in G\}$. We will mostly use this reformulation.

Throughout, $Y$ carries the discrete topology, $Y^{X}$ the topology of pointwise convergence (i.e. the product topology), and $Y^{X}/_{\approx_{G}}$ the corresponding quotient topology. For $f\in Y^{X}$ we write $[f]=[f]_{\approx_{G}}$ for its equivalence class and $\pi_{\approx_{G}}\colon Y^{X}\to Y^{X}/_{\approx_{G}}$, $f\mapsto[f]$, for the quotient map. For finite $F\subseteq X$ we write $V_{F}(f)=\{g\in Y^{X}\mid g|_{F}=f|_{F}\}$; these sets form a base of the topology of $Y^{X}$. Notice that $f\approx_{G}g$ implies $f|_{F}\approx_{G}g|_{F}$ in $Y^{F}$ for every $F\subseteq X$.

The following lemma is the main motivation for introducing the notion of local equality modulo $G$.

###### Lemma 3.2 ([11, Lem. 4]).

If $G\curvearrowright Y$ is oligomorphic, and $X$ is countable, then the space $Y^{X}/_{\approx_{G}}$ is compact and Hausdorff.

A proof can be found in [11, Lem. 4]. The idea is to show that the map $[f]\mapsto\bigl([f|_{F}]\bigr)_{F\in[X]^{<\omega}}$ is a homeomorphism of $Y^{X}/_{\approx_{G}}$ onto a closed subspace of the compact Hausdorff space $\prod_{F\in[X]^{<\omega}}Y^{F}/_{\approx_{G}}$, whose factors are finite and discrete as $G$ is oligomorphic.

Local equality modulo $G$ only expresses agreement on finite sets. The following lemma is a consequence of the compactness of the spaces $Y^{X}/_{\approx_{G}}$ (Lemma 3.2).

###### Lemma 3.3 ([11, Lem. 3]).

Let $G\curvearrowright Y$ be oligomorphic with $Y$ countable, let $X$ be countable and let $f,g\in Y^{X}$ with $f\approx_{G}g$. Then $f$ equals $g$ globally modulo $\overline{G}$.

Finally, the following lemma allows us to lift convergence of a sequence in $Y^{X}/_{\approx_{G}}$ to the convergence of a sequence in $Y^{X}$. A proof (in the special case of Siggers operations) is found in [3, Lemma 4.2].

###### Lemma 3.4.

Let $G\curvearrowright Y$ be a permutation group, $X$ countable, $(f_{n})_{n\in\mathbb{N}}$ a sequence in $Y^{X}$ and $f\in Y^{X}$. Then the following are equivalent:

- (i) The sequence $([f_{n}])_{n\in\mathbb{N}}$ converges to $[f]$ in $Y^{X}/_{\approx_{G}}$.

- (ii) There exists a sequence $(\alpha_{n})_{n\in\mathbb{N}}$ in $G$ such that $(\alpha_{n}\circ f_{n})_{n\in\mathbb{N}}$ converges to $f$ in $Y^{X}$.

## 4. Cognacy

The goal of this section is to identify sets of operations on which every projective clone homomorphism $\xi$ is necessarily constant. To this end, we exploit a property specific to projective clone homomorphisms: they map all unary operations to the same element $\pi_{1}^{1}$ of the clone of projections $\mathcal{P}$. The notion of cognacy is built on this property and yields a sufficient condition for the constancy of projective clone homomorphisms on certain sets: whenever two operations are cognate, their images under $\xi$ agree (see Corollary 4.6).

Let $D$ be a countably infinite set, $G\curvearrowright D$ an oligomorphic permutation group and $\overline{G}\subseteq D^{D}$ its closure in the topology of pointwise convergence. Let $\mathcal{D}$ be a closed function clone on $D$ that contains $G$. Since $\mathcal{D}$ is closed, it also contains $\overline{G}$. We fix an enumeration $d_{0},d_{1},\dots$ of $D$ and set $D_{n}=\{d_{0},\dots,d_{n}\}$.

###### Definition 4.1.

The operations $f,g\in\mathcal{D}^{(k)}$ are *cognate* if there are $L\in\mathcal{D}^{(k)}$ and elements $e_{1},\dots,e_{k},e_{1}^{\prime},\dots,e_{k}^{\prime}\in\overline{G}$ such that

$$f\approx_{G}L(e_{1},\dots,e_{k})\qquad\text{and}\qquad L(e_{1}^{\prime},\dots,e_{k}^{\prime})\approx_{G}g.$$

We call $L$ a *cognacy witness* for $f$ and $g$.
For a finite set $F\subseteq D$ the operations $f$ and $g$ are *F-cognate* if there is $L_{F}\in\mathcal{D}^{(k)}$ such that both identities in (1) hold on $F^{k}$.
The operations $f$ and $g$ are *finitely cognate* if they are $F$-cognate for every finite $F\subseteq D$.

###### Remark 4.2.

Notice that cognacy is symmetric, and that $f\approx_{G}g$ implies that $f$ and $g$ are cognate, as witnessed by $L=f$ and $e_{i}=e^{\prime}_{i}=\mathrm{id}$.

The following lemma is an immediate consequence of the above definitions.

###### Lemma 4.3.

If $f\approx_{G}g$ and $g$ is (finitely) cognate with $h$, then $f$ is (finitely) cognate with $h$.

###### Proof.

The same witness establishes cognacy, and the same family of witnesses establishes finite cognacy. ∎

As a corollary, we obtain that the notion of (finite) cognacy is well-defined on the equivalence classes of local equality modulo $G$ from Section 3.

###### Corollary 4.4.

For $f,g\in\mathcal{D}^{(k)}$ the following are equivalent.

- (i) $f$ and $g$ are (finitely) cognate.

- (ii) For all $f^{\prime}\in[f]$ and $g^{\prime}\in[g]$ the operations $f^{\prime}$ and $g^{\prime}$ are (finitely) cognate.

Whenever these conditions are satisfied, we say that $[f]$ and $[g]$ are (finitely) cognate.

###### Proof.

The implication $(ii)\implies(i)$ is immediate. Suppose $f$ and $g$ are (finitely) cognate and let $f^{\prime}\in[f]$ and $g^{\prime}\in[g]$. By applying Lemma 4.3 twice, using the symmetry of (finite) cognacy, we obtain that $f^{\prime}$ and $g^{\prime}$ are (finitely) cognate. ∎

We now use the setting of Section 3 to show that the notions of finite cognacy and cognacy agree.

###### Proposition 4.5.

Let $f,g\in\mathcal{D}^{(k)}$. Then $f$ and $g$ are finitely cognate if and only if they are cognate.

###### Proof.

Clearly, cognacy implies finite cognacy.
Conversely, let $f$ and $g$ be finitely cognate and let $L_{n}\in\mathcal{D}^{(k)}$ and $\alpha_{n,j},\alpha^{\prime}_{n,j}\in G$ be finite cognacy witnesses for $F=D_{n}$, i.e.

$$f\approx_{G}L_{n}(\alpha_{n,1},\dots,\alpha_{n,k})\qquad\text{and}\qquad L_{n}(\alpha^{\prime}_{n,1},\dots,\alpha^{\prime}_{n,k})\approx_{G}g$$

hold on $D_{n}^{k}$.

*Inner normalisation.* We first normalise all $\alpha_{n,j}$ and $\alpha^{\prime}_{n,j}$ simultaneously by a single element of $G$ from the outside. To this end, let $G$ act diagonally on $D^{2k}$, which is again oligomorphic, and consider the functions

$$a_{n}\colon D\to D^{2k},\quad x\mapsto\left(\alpha_{n,1}(x),\dots,\alpha_{n,k}(x),\alpha^{\prime}_{n,1}(x),\dots,\alpha^{\prime}_{n,k}(x)\right).$$

By Lemma 3.2, the sequence $([a_{n}])_{n\in\mathbb{N}}$ in $(D^{2k})^{D}/_{\approx_{G}}$ admits a subsequence converging to some $[e]$. Applying the convergence lifting Lemma 3.4 yields a sequence $(\sigma_{n})_{n\in\mathbb{N}}$ in $G$ with $\sigma_{n}\circ a_{n}$ converging to $e$ in $(D^{2k})^{D}$ along the subsequence. Writing $e=(e_{1},\dots,e_{k},e^{\prime}_{1},\dots,e^{\prime}_{k})$, this means that $\sigma_{n}\circ\alpha_{n,j}\to e_{j}$ and $\sigma_{n}\circ\alpha^{\prime}_{n,j}\to e^{\prime}_{j}$ along the subsequence for all $j\leqslant k$. Since they are limits of elements of $G$, we have $e_{j},e^{\prime}_{j}\in\overline{G}$.

*A global witness.* After reindexing the convergent subsequence, define $L_{n}^{*}=L_{n}(\sigma_{n}^{-1},\dots,\sigma_{n}^{-1})\in\mathcal{D}^{(k)}$. These functions are finite cognacy witnesses for $D_{n}$ since they satisfy:

$$f\approx_{G}L_{n}^{*}(\sigma_{n}\circ\alpha_{n,1},\dots,\sigma_{n}\circ\alpha_{n,k})\qquad\text{and}\qquad L_{n}^{*}(\sigma_{n}\circ\alpha^{\prime}_{n,1},\dots,\sigma_{n}\circ\alpha^{\prime}_{n,k})\approx_{G}g$$

on $D_{n}^{k}$. Again, by the Compactness Lemma 3.2, the sequence $([L_{n}^{*}])_{n\in\mathbb{N}}$ in $D^{D^{k}}/_{\approx_{G}}$ admits a subsequence $[L_{i}^{*}]_{i\in I}$ converging to some $[L]$. We claim that $L$ is a cognacy witness for $f$ and $g$ satisfying the identities

$$f\approx_{G}L(e_{1},\dots,e_{k})\qquad\text{and}\qquad L(e^{\prime}_{1},\dots,e^{\prime}_{k})\approx_{G}g.$$

Indeed, by (3), the sequence $[L_{n}^{*}(\sigma_{n}\circ\alpha_{n,1},\dots,\sigma_{n}\circ\alpha_{n,k})]$ converges to $[f]$ and along the subsequence $([L_{i}^{*}])_{i\in I}$ it converges to $[L(e_{1},\dots,e_{k})]$. Since $D^{D^{k}}/_{\approx_{G}}$ is Hausdorff by Lemma 3.2, we conclude that $[f]=[L(e_{1},\dots,e_{k})]$, i.e. $f\approx_{G}L(e_{1},\dots,e_{k})$. The same argument applied to $g$ yields $[g]=[L(e^{\prime}_{1},\dots,e^{\prime}_{k})]$. ∎

As a corollary, we obtain that even finite cognacy of two operations is sufficient for their images to agree under every projective clone homomorphism.

###### Corollary 4.6.

Let $\xi\colon\mathcal{D}\to\mathcal{P}$ be a projective clone homomorphism, and let $f$ and $g$ be finitely cognate. Then $\xi(f)=\xi(g)$.

###### Proof.

By Proposition 4.5, $f$ and $g$ are cognate. Let $L$ be a cognacy witness. By Lemma 3.3, $f$ and $L(e_{1},\dots,e_{k})$ are globally equal modulo $\overline{G}$, and since $\xi$ maps unary operations to $\pi^{1}_{1}$, we obtain $\xi(f)=\xi(L(e_{1},\dots,e_{k}))=\xi(L)$; similarly $\xi(g)=\xi(L)$. ∎

## 5. Ramsey: every operation is cognate with a canonical one

Throughout this section, we work in the setting of Section 4, where moreover $G=\Aut(\Delta)$ for a countably infinite homogeneous Ramsey structure $\Delta$ in a finite relational language, all of whose relations have arity at most $r$, for some $r\in\mathbb{N}_{\geqslant 2}$. For $s,t\in D^{m}$ we write $s\equiv t$ if $s$ and $t$ lie in the same orbit of the componentwise action of $G$ on $D^{m}$, and we write $\text{\(\mathchar 525\)}_{r}$ for the set of orbits of the componentwise action of $G$ on $D^{r}$, which is finite since $G$ is oligomorphic. Operations are applied to tuples componentwise, i.e. for $g\colon D^{k}\to D$ and $s^{1},\dots,s^{k}\in D^{m}$ we write $g(s^{1},\dots,s^{k})=\bigl(g(s^{1}_{1},\dots,s^{k}_{1}),\dots,g(s^{1}_{m},\dots,s^{k}_{m})\bigr)$. The following notion of canonicity is taken from [9].

###### Definition 5.1.

An operation $g\colon D^{k}\to D$ is *canonical* if for all $m\geqslant 1$ and all $s^{1},\dots,s^{k},t^{1},\dots,t^{k}\in D^{m}$ with $s^{i}\equiv t^{i}$ for all $i\leqslant k$ we have $g(s^{1},\dots,s^{k})\equiv g(t^{1},\dots,t^{k})$. If this holds for all tuples with entries in a set $F\subseteq D$, we say that $g$ is *canonical on $F$*.

Since $\Delta$ is homogeneous in a finite relational language, the orbit of a tuple is determined by the orbits of its $r$-subtuples. Hence, it suffices to check canonicity for $m=r$, and a canonical $g$ induces a map $\text{beh}(g)\colon\text{\(\mathchar 525\)}_{r}^{k}\to\text{\(\mathchar 525\)}_{r}$, its *behaviour*; canonical operations with the same behaviour are locally equal modulo $G$.

Since $\Delta$ is Ramsey, the following is a direct consequence of [9, Lemma 8]. It is obtained from the Canonisation Theorem [11, Thm. 5] using a characterisation of the Ramsey property [20], as well.

###### Lemma 5.2.

Let $f\in\mathcal{D}^{(k)}$ and $F\subseteq D$ finite. Then there are $\alpha_{1},\dots,\alpha_{k}\in G$ such that $f(\alpha_{1},\dots,\alpha_{k})$ is canonical on $F$.

###### Lemma 5.3.

For every $f\in\mathcal{D}^{(k)}$ there exists some $N_{f}\in\mathbb{N}$ such that a canonical $g\in\mathcal{D}^{(k)}$ is cognate with $f$ if and only if it is $D_{N_{f}}$-cognate with $f$. Moreover, if $f^{\prime}\in\mathcal{D}^{(k)}$ agrees with $f$ on $D_{N_{f}}^{k}$, then some canonical $g\in\mathcal{D}^{(k)}$ is cognate with both $f$ and $f^{\prime}$.

###### Proof.

By Lemma 5.2, for every $n$ there are $\alpha^{(n)}_{1},\dots,\alpha^{(n)}_{k}\in G$ such that $f(\alpha^{(n)}_{1},\dots,\alpha^{(n)}_{k})$ is canonical on $D_{n}$. By Lemmas 3.2 and 3.4, a subsequence converges modulo $G$ to some $g\in\mathcal{D}^{(k)}$, which is canonical; $f$ and $g$ are finitely cognate (with $L_{F}=f$), hence cognate by Proposition 4.5. So every operation in $\mathcal{D}^{(k)}$ is cognate with a canonical one.

There are only finitely many $\approx_{G}$-classes of canonical operations, and the set of those classes that are $D_{n}$-cognate with $f$ decreases in $n$. Hence it is constant from some $N_{f}$ on, and then consists of the classes finitely cognate, i.e. by Proposition 4.5 cognate, with $f$.

For the second statement, let $g$ be canonical and cognate with $f^{\prime}$. Then $g$ is $D_{N_{f}}$-cognate with $f^{\prime}$, hence with $f$, so $g$ is cognate with $f$. ∎

## 6. Automatic Continuity

We prove the main theorem and derive Corollary 1.1.

See 1

###### Proof.

Let $\xi:\mathcal{D}\to\mathcal{P}$ be a clone homomorphism. In [8, Lem. 3.4] it is shown that continuity of a projective clone homomorphism only depends on the continuity of the restriction to the binary fragment $\xi|_{\mathcal{D}^{(2)}}$. Although the following argument applies to each $k$-ary fragment $\mathcal{D}^{(k)}$ of the function clone $\mathcal{D}$, we use this result and restrict attention to $k=2$ for readability.

*Continuity.* Let $f\in\mathcal{D}^{(2)}$ and let $f^{\prime}\in\mathcal{D}^{(2)}$ agree with $f$ on $D_{N_{f}}^{2}$. By Lemma 5.3, the function $f^{\prime}$ is cognate with some canonical function $g$ which is cognate with $f$. As the images of cognate operations under any projective clone homomorphism agree by Corollary 4.6, we conclude that

$$\xi(f^{\prime})=\xi(g)=\xi(f).$$

So $\xi$ is constant on the open neighbourhood $V_{D_{N_{f}}^{2}}(f)=\bigl\{h\in\mathcal{D}^{(2)}\mid h|_{D_{N_{f}}^{2}}=f|_{D_{N_{f}}^{2}}\bigr\}$ of $f$. Hence, $\xi|_{\mathcal{D}^{(2)}}$ is locally constant, thus continuous, and we conclude that all of $\xi$ is continuous.

Uniform continuity follows from continuity by a result in [10] as noted in [2, Prop. 6.4].

∎

###### Remark.

We remark that the result holds verbatim for clone homomorphisms to any idempotent clone (instead of $\mathcal{P}$).

We conclude with the consequences for first-order reducts announced in Corollary 1.1.

See 1.1

###### Proof.

Theorem 1 proves the equivalence of $(i)$ and $(i^{\prime})$. The primed equivalences are shown in [5] and the non-prime equivalences in [10]. ∎
