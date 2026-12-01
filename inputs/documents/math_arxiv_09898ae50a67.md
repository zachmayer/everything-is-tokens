---
url: https://arxiv.org/abs/2611.20774v1
published: 2026-11-16T09:22:53+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Flat and very flat pro-quasi-coherent pro-sheaves on ind-schemes

## Abstract.

This is a paper about homological algebra of flat pro-quasi-coherent pro-sheaves. We recall and collect various techniques such as accessibility and deconstructibility, and adopt them to ind-schemes under various assumptions. We also discuss the foundations of the notion of an ind-scheme.

## 1. Introduction

According to the discussion in [5, Section 7.11], there are two kinds of quasi-coherent module objects over an ind-scheme. In the terminology of the present author’s book [33, Chapters 2–3], they are called the *quasi-coherent torsion sheaves* and the *pro-quasi-coherent pro-sheaves*. In this paper, we study the pro-quasi-coherent pro-sheaves.

The category of arbitrary pro-quasi-coherent pro-sheaves on ind-scheme or a formal scheme is *not* well-behaved from the homological algebra standpoint [5, Section 7.11.3], [33, Examples 3.1 and 3.8(1)], [30, Example 2.7(1)]. The first approximate explanation is that the functors of inverse image of quasi-coherent sheaves with respect to closed immersions of schemes are *not* exact (and the functor of projective limit of countable sequences of abelian groups is *not* exact, either). In this paper, we restrict ourselves to the category of *flat pro-quasi-coherent pro-sheaves*, which is a well-behaved exact category where one can do homological algebra.

The identification of flat pro-quasi-coherent pro-sheaves on a strict ind-affine $\aleph_{0}$-ind-scheme $\mathfrak{U}=\Spf\mathfrak{R}$ with flat contramodules over the related topological commutative ring $\mathfrak{R}$ was pointed out in [33, Example 3.8(2)]. It became a geometric motivation for the study of flat contramodules over complete, separated topological rings with a countable base of neighborhoods of zero consisting of open two-sided ideals in the paper [35, Sections 7–13] (see [35, Example 8.9]). In the present paper, go back to the geometric language and generalize some contramodule-theoretic results of [35] (as well as [29, Appendix E], [42], etc.) to flat pro-quasi-coherent pro-sheaves over non-ind-affine ind-schemes.

*Ind-schemes* (and morphisms of ind-schemes) are represented by filtered inductive systems of schemes, with the transition morphisms usually presumed to be closed immersions. Various classes of ind-schemes and morphisms of ind-schemes are conventionally defined by imposing conditions on the filtered inductive systems representing such ind-schemes and morphisms.

A subtle issue in the foundations of the theory arises immediately. Suppose that we are given an ind-scheme $\mathfrak{X}$, represented by a directed diagram of schemes $(Y_{\delta^{\prime}}\to Y_{\delta^{\prime\prime}})_{\delta^{\prime}\leq\delta^{\prime\prime}\in\Delta}$, and this directed diagram has some good property $\mathbf{P}$. Suppose further that the same ind-scheme $\mathfrak{X}$ is represented by another directed diagram of schemes $(Z_{\epsilon^{\prime}}\to Z_{\epsilon^{\prime\prime}})_{\epsilon^{\prime}\leq\epsilon^{\prime\prime}\in\mathrm{E}}$, and that second directed diagram representing $\mathfrak{X}$ has another good property $\mathbf{Q}$. Can one find a directed diagram $(X_{\gamma^{\prime}}\to X_{\gamma^{\prime\prime}})_{\gamma^{\prime}\leq\gamma^{\prime\prime}\in\Gamma}$ representing $\mathfrak{X}$ that has *both the good properties $\mathbf{P}$ and $\mathbf{Q}$* ?

The same question applies to directed diagrams of morphisms of schemes representing morphisms of ind-schemes, and their properties. Without a positive answer to this kind of questions, requiring an ind-scheme or a morphism of ind-schemes to be “both ind-$\mathbf{P}$ and ind-$\mathbf{Q}$” becomes ambiguous at best, or useless at worst.

In Section 2 of the present paper, which builds upon [33, Chapter 1], we discuss the foundations of the notion of an ind-scheme, concentrating in particular on the class of questions described above. The exact category $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ of flat pro-quasi-coherent pro-sheaves on an ind-scheme $\mathfrak{X}$ and its full subcategory $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{vfl}}\subset\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ of *very flat* pro-quasi-coherent pro-sheaves are defined in the next Section 3.

In the subsequent Sections 4–6, we recall various techniques from (set-theoretical and other) homological algebra and apply them to flat pro-quasi-coherent pro-sheaves. In particular, we prove that the category $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ is accessible ($\aleph_{1}$-accessible for an ind-quasi-compact ind-quasi-separated $\aleph_{0}$-ind-scheme $\mathfrak{X}$), and that the classes of flat and very flat pro-quasi-coherent pro-sheaves $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ and $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{vfl}}$ are deconstructible. We also spell out an argument proving $\Ext^{1}$-orthogonality of flat pro-quasi-coherent pro-sheaves with certain levelwise conditions along the directed diagram of schemes representing $\mathfrak{X}$, which was invented in the recent book manuscript [41, Section 8.5]. All of these results are also extended to some classes of complexes of flat and very flat pro-quasi-coherent pro-sheaves.

### Acknowledgement

I am grateful to Jan Št​’ovíček and Michal Hrbek for helpful discussions. The author is supported by the GAČR project 26-22734S and the Institute of Mathematics, Czech Academy of Sciences (research plan RVO: 67985840).

## 2. Preliminaries on Ind-Schemes

### 2.1. The basics of ind-schemes

We can recommend the notes [53], the unfinished manuscript [5, Section 7.11], and the book [33] as the reference sources on ind-schemes.

In this section, we consider diagrams indexed by directed posets. The terms “filtered inductive system”, “direct system”, and “directed diagram” are used as synonymous. A substantial discussion of the difference between and the essential equivalence of the directed and the filtered colimits can be found in the book [1, Theorem 1.5] and the paper [2].

Given a category $\mathsf{K}$, the category $\Ind\mathsf{K}$ of *ind-objects* in $\mathsf{K}$ is defined as the following full subcategory of the category $\mathsf{Sets}^{\mathsf{K}^{\mathsf{op}}}$ of contravariant functors from $\mathsf{K}$ to the category of sets $\mathsf{Sets}$. To every object $K\in\mathsf{K}$, the representable functor $\Mor_{\mathsf{K}}({-},K)\colon\mathsf{K}^{\mathsf{op}}\longrightarrow\mathsf{Sets}$ is assigned (where $\Mor_{\mathsf{K}}({-},{-})$ denotes the set of morphisms in $\mathsf{K}$). The full subcategory $\Ind\mathsf{K}\subset\mathsf{Sets}^{\mathsf{K}^{\mathsf{op}}}$ consists of all the filtered inductive limits of representable functors.

Let $\Gamma$ be a directed poset and $(K_{\gamma}\to K_{\delta})_{\gamma<\delta\in\Gamma}$ be a $\Gamma$-indexed diagram in $\mathsf{K}$. Then the corresponding ind-object, denoted by $\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}K_{\gamma}\in\Ind\mathsf{K}$, represents the functor $\mathsf{K}^{\mathsf{op}}\longrightarrow\mathsf{Sets}$ given by the rule $L\longmapsto\varinjlim_{\gamma\in\Gamma}\Mor_{\mathsf{K}}(L,K_{\gamma})$. Accordingly, the sets of morphisms in $\Ind\mathsf{K}$ are computed by the formula

$$\Mor_{\Ind\mathsf{K}}(\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\delta\in\Delta}L_{\delta},\>\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}K_{\gamma})=\varprojlim\nolimits_{\delta\in\Delta}\varinjlim\nolimits_{\gamma\in\Gamma}\Mor_{\mathsf{K}}(L_{\delta},K_{\gamma})$$

for any two directed posets $\Delta$ and $\Gamma$ and any two diagrams $(L_{\delta}\in\mathsf{K})_{\delta\in\Delta}$ and $(K_{\gamma}\in\mathsf{K})_{\gamma\in\Gamma}$ in the category $\mathsf{K}$.

The standard references on ind-objects in categories are [3, Section I.8] and [22, Section 6]. See also [33, Section 1.1], [32, Section 9], and/or [20].

###### Remark 2.1.

Somewhat confusingly, ind-schemes are *not* defined as ind-objects in the category of schemes $\mathsf{Sch}$. This can be explained as follows.

Let $\Xi$ be an infinite set and $(U_{\xi})_{\xi\in\Xi}$ be a family of nonempty affine schemes indexed by $\Xi$. Then the coproduct $X=\coprod_{\xi\in\Xi}U_{\xi}$ exists in the category of schemes; this is simply the disjoint/disconnected union of the schemes $U_{\xi}$. So $X$ is not an affine scheme (and in fact, not a quasi-compact scheme); but $X$ is still a scheme.

On the other hand, denote by $\Gamma$ the directed poset of all finite subsets of $\Xi$, ordered by inclusion. Then $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}\coprod_{\xi\in\gamma}U_{\xi}$ is an ind-object in the category of schemes. In fact, $\mathfrak{X}$ is ind-object in the category of affine schemes, as it is represented by the filtered inductive system of affine schemes $\coprod_{\xi\in\gamma}U_{\xi}$.

Now there is a natural morphism $\mathfrak{X}\longrightarrow X$ of ind-objects in the category of schemes. But this morphism is *never* an isomorphism, and in fact, there is *no* natural morphism from $X$ to $\mathfrak{X}$ in the category of ind-objects in schemes. Indeed, for any scheme $Y$, any morphism $Y\longrightarrow\mathfrak{X}$ in the category of ind-objects in schemes $\Ind(\mathsf{Sch})$ would factorize as $Y\longrightarrow\coprod_{\xi\in\gamma}U_{\xi}\longrightarrow\mathfrak{X}$ for some $\gamma\in\Gamma$.

So, say, the countable disjoint union of points $U_{\xi}=\Spec k$, where $k$ is any field, gets represented by two quite different objects $X$ and $\mathfrak{X}$ in the category $\Ind(\mathsf{Sch})$ of ind-objects in schemes. This is obviously an instance of undesirable behavior. The proper definition of an ind-scheme (as opposed to an ind-object in schemes) is designed, in particular, to avoid this phenomenon.

Instead of thinking of ind-schemes as ind-objects in the category of schemes, which means a certain kind of functors $\mathsf{Sch}^{\mathsf{op}}\longrightarrow\mathsf{Sets}$, the proper approach to defining ind-schemes is to view them as functors $\mathsf{AffSch}^{\mathsf{op}}\longrightarrow\mathsf{Sets}$ from the category of *affine* schemes $\mathsf{AffSch}$ to the category of sets. So, to any scheme $X$, the functor $\mathsf{AffSch}^{\mathsf{op}}\longrightarrow\mathsf{Sets}$ given by the rule $U\longmapsto\Mor_{\mathsf{Sch}}(U,X)$ is assigned.

For a directed poset $\Gamma$ and a $\Gamma$-indexed diagram of schemes $(X_{\gamma}\to X_{\delta})_{\gamma<\delta\in\Gamma}$, one considers the functor $\mathsf{AffSch}^{\mathsf{op}}\longrightarrow\mathsf{Sets}$ taking any affine scheme $U$ to the set $\varinjlim_{\gamma\in\Gamma}\Mor_{\mathsf{Sch}}(U,X_{\gamma})$. An *ind-scheme* is a functor $\mathsf{AffSch}^{\mathsf{op}}\longrightarrow\mathsf{Sets}$ represented by some directed diagram of schemes $(X_{\gamma})_{\gamma\in\Gamma}$ in this way.

An alternative approach uses functors on the category of concentrated (i. e., quasi-compact quasi-separated) schemes $\mathsf{CSch}$ instead of the affine ones. For a directed poset $\Gamma$ and a $\Gamma$-indexed diagram of schemes $(X_{\gamma}\to X_{\delta})_{\gamma<\delta\in\Gamma}$, consider the functor $\mathsf{CSch}^{\mathsf{op}}\longrightarrow\mathsf{Sets}$ given by the same rule $Z\longmapsto\varinjlim_{\gamma\in\Gamma}\Mor_{\mathsf{Sch}}(Z,X_{\gamma})$. Then the category of ind-schemes is equivalent to the category of functors $\mathsf{CSch}^{\mathsf{op}}\longrightarrow\mathsf{Sets}$ represented by directed diagrams of schemes.

The point is that, for any scheme $X$, the functor $\mathsf{CSch}^{\mathsf{op}}\longrightarrow\mathsf{Sets}$ represented by $X$ is a *sheaf* in the Zariski topology on the category of concentrated schemes. Moreover, the filtered inductive limit functors in the categories of presheaves of sets and sheaves of sets on $\mathsf{CSch}$ agree, due to the finite nature of the Zariski topology on concentrated schemes. Finally, the category of sheaves of sets on $\mathsf{CSch}$ is equivalent to the category of sheaves of sets on $\mathsf{AffSch}$. This argument can be found in [33, Section 1.2].

It follows from the discussion in the preceding two paragraphs that the full subcategory of ind-schemes representable by filtered inductive systems of concentrated schemes is equivalent to the category $\Ind(\mathsf{CSch})$ of ind-objects in $\mathsf{CSch}$. Ind-schemes representable by filtered inductive systems of concentrated schemes are said to be *ind-concentrated* (or *ind-quasi-compact ind-quasi-separated*). In this paper, we are only interested in ind-concentrated ind-schemes.

An ind-scheme is said to be *strict* if it is representable by a filtered inductive system $(X_{\gamma}\to X_{\delta})_{\gamma<\delta\in\Gamma}$ whose transition morphisms $i_{\gamma\delta}\colon X_{\gamma}\longrightarrow X_{\delta}$ are *closed immersions* of schemes. An *$\aleph_{0}$-ind-scheme* is an ind-scheme representable by a direct system $(X_{\gamma})_{\gamma\in\Gamma}$ indexed by a *countable* directed poset $\Gamma$ (or equivalently, by the directed poset of positive integers $\Gamma=\mathbb{Z}_{\geq 1}$). In this paper, we are only interested in strict $\aleph_{0}$-ind-schemes.

The previous two paragraphs raise an immediate question. Is imposing such and other similar conditions on a filtered inductive system $(X_{\gamma}\to X_{\delta})_{\gamma<\delta\in\Gamma}$ *separately* equivalent to imposing them *simultaneously*? Given an ind-scheme $\mathfrak{X}$, suppose that it is represented by a filtered inductive system of schemes $(Y_{\delta})_{\gamma\in\Delta}$ having some good properties, and the same ind-scheme $\mathfrak{X}$ is also represented by a filtered inductive system of schemes $(Z_{\lambda})_{\gamma\in\Lambda}$ having some other good properties. Does it follow that one can represent $\mathfrak{X}$ by a filtered inductive system $(X_{\gamma})_{\gamma\in\Gamma}$ *combining both sets of good properties* at the same time?

We continue the discussion of this issue started in [33, Section 1.2]. It turns out that some of such questions can be answered positively with the naïve definition of an ind-scheme as an object of $\Ind(\mathsf{Sch})$, but get negative answers with the more advanced definition of an ind-scheme as an object of $\mathsf{Sets}^{\mathsf{AffSch}^{\mathsf{op}}}$ or $\mathsf{Sets}^{\mathsf{CSch}^{\mathsf{op}}}$.

Let us start with restating a particular lemma from The Stacks project, which is highly relevant to the basics of ind-schemes.

###### Lemma 2.2.

Let $X\longrightarrow Y\longrightarrow Z$ be morphisms of schemes.

(a) Assume that the composition $X\longrightarrow Z$ is a locally closed immersion. Then the morphism $X\longrightarrow Y$ is a locally closed immersion.

(b) Assume that the composition $X\longrightarrow Z$ is a quasi-compact locally closed immersion, while the morphism $Y\longrightarrow Z$ is quasi-separated. Then $X\longrightarrow Y$ is a quasi-compact locally closed immersion.

(c) Assume that the composition $X\longrightarrow Z$ is a closed immersion, while the morphism $Y\longrightarrow Z$ is separated. Then $X\longrightarrow Y$ is a closed immersion.

(d) In particular, if the composition $X\longrightarrow Z$ is a closed immersion and $Y$ is a quasi-separated scheme, then the morphism $X\longrightarrow Y$ is a quasi-compact locally closed immersion.

(e) In particular, if the composition $X\longrightarrow Z$ is a closed immersion and $Y$ is a separated scheme, then the morphism $X\longrightarrow Y$ is a closed immersion.

###### Proof.

Parts (a–c) are [21, Definition Tag 01IO and Lemma Tag 07RK]. Parts (a) and (c) were also restated in [33, Lemma 1.2(a–b)]. Part (d) follows from (b), since any closed immersion of schemes is an affine (hence quasi-compact) morphism, and any morphism from a quasi-separated scheme is quasi-separated [21, Lemma Tag 01KV]. Part (e) similarly follows (c); see [33, Lemma 1.2(c)]. ∎

###### Corollary 2.3.

(a) Suppose that $\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\delta\in\Delta}Y_{\delta}\simeq\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\lambda\in\Lambda}Z_{\lambda}$ in $\Ind(\mathsf{Sch})$, where $(Y_{\delta})_{\delta\in\Delta}$ is a direct system of quasi-separated schemes, while $(Z_{\lambda})_{\lambda\in\Lambda}$ is a direct system of closed immersions of schemes. Then all the schemes $Z_{\lambda}$ are quasi-separated.

(b) Suppose that $\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\delta\in\Delta}Y_{\delta}\simeq\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\lambda\in\Lambda}Z_{\lambda}$ in $\Ind(\mathsf{Sch})$, where $(Y_{\delta})_{\delta\in\Delta}$ is a direct system of semi-separated schemes, while $(Z_{\lambda})_{\lambda\in\Lambda}$ is a direct system of closed immersions of schemes. Then all the schemes $Z_{\lambda}$ are semi-separated.

(c) Suppose that $\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\delta\in\Delta}Y_{\delta}\simeq\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\lambda\in\Lambda}Z_{\lambda}$ in $\Ind(\mathsf{Sch})$, where $(Y_{\delta})_{\delta\in\Delta}$ is a direct system of Noetherian schemes, while $(Z_{\lambda})_{\lambda\in\Lambda}$ is a direct system of closed immersions of schemes. Then all the schemes $Z_{\lambda}$ are Noetherian.

(d) Suppose that $\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\delta\in\Delta}Y_{\delta}\simeq\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\lambda\in\Lambda}Z_{\lambda}$ in $\Ind(\mathsf{Sch})$, where $(Y_{\delta})_{\delta\in\Delta}$ is a direct system of quasi-compact quasi-separated schemes, while $(Z_{\lambda})_{\lambda\in\Lambda}$ is a direct system of closed immersions of schemes. Then all the schemes $Z_{\lambda}$ are quasi-compact and quasi-separated.

(e) Suppose that $\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\delta\in\Delta}Y_{\delta}\simeq\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\lambda\in\Lambda}Z_{\lambda}$ in $\Ind(\mathsf{Sch})$, where $(Y_{\delta})_{\delta\in\Delta}$ is a direct system of affine schemes, while $(Z_{\lambda})_{\lambda\in\Lambda}$ is a direct system of closed immersions of schemes. Then all the schemes $Z_{\lambda}$ are affine.

###### Proof.

Put $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\delta\in\Delta}Y_{\delta}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\lambda\in\Lambda}Z_{\lambda}\in\Ind(\mathsf{Sch})$. Let $\lambda^{\prime}\in\Lambda$ be an index. By the definition of the category $\Ind(\mathsf{Sch})$, the natural morphism $Z_{\lambda^{\prime}}\longrightarrow\mathfrak{X}$ factorizes through the natural morphism $Y_{\delta}\longrightarrow\mathfrak{X}$ for some $\delta\in\Delta$, while the morphism $Y_{\delta}\longrightarrow\mathfrak{X}$ factorizes through the natural morphism $Z_{\lambda^{\prime\prime}}\longrightarrow\mathfrak{X}$ for some $\lambda^{\prime\prime}\in\Lambda$. Furthermore, all closed immersions of schemes are monomorphisms in $\mathsf{Sch}$; so $(Z_{\lambda})_{\lambda\in\Lambda}$ is a direct system of monomorphisms in $\mathsf{Sch}$, and it follows that $Z_{\lambda^{\prime\prime}}\longrightarrow\mathfrak{X}$ is a monomorphism in $\Ind(\mathsf{Sch})$. Hence the composition $Z_{\lambda^{\prime}}\longrightarrow Y_{\delta}\longrightarrow Z_{\lambda^{\prime\prime}}$ is equal to the transition morphism $i_{\lambda^{\prime}\lambda^{\prime\prime}}\colon Z_{\lambda^{\prime}}\longrightarrow Z_{\lambda^{\prime\prime}}$ in the direct system $(Z_{\lambda})_{\lambda\in\Lambda}$.

By Lemma 2.2(a), it follows that $Z_{\lambda^{\prime}}\longrightarrow Y_{\delta}$ is a locally closed immersion of schemes. Hence, if $Y_{\delta}$ is a quasi-separated scheme, then so is $Z_{\lambda^{\prime}}$. For the same reason, if $Y_{\delta}$ is a semi-separated scheme, then so is $Z_{\lambda^{\prime}}$. Similarly, if $Y_{\delta}$ is a Noetherian scheme, then so is $Z_{\lambda^{\prime}}$. Furthermore, if $Y_{\delta}$ is a quasi-separated scheme, then $Z_{\lambda^{\prime}}\longrightarrow Y_{\delta}$ is a quasi-compact morphism by Lemma 2.2(d). Hence, if $Y_{\delta}$ is a quasi-compact quasi-separated scheme, then $Z_{\lambda^{\prime}}$ is a quasi-compact quasi-separated scheme, too. Finally, if $Y_{\delta}$ is an affine scheme, then $Z_{\lambda^{\prime}}\longrightarrow Y_{\delta}$ is a closed immersion by Lemma 2.2(e). Hence $Z_{\lambda^{\prime}}$ is an affine scheme, too. ∎

Parts (b), (c), and (e) of Corollary 2.3 are also applicable to direct systems of concentrated schemes and isomorphisms in $\Ind(\mathsf{CSch})$. Notice that, for any full subcategory $\mathsf{L}\subset\mathsf{K}$, the category of ind-objects $\Ind\mathsf{L}$ is a full subcategory in $\Ind\mathsf{K}$. In particular, $\Ind(\mathsf{CSch})$ is a full subcategory in $\Ind(\mathsf{Sch})$; so the assertions specialize to the case of concentrated schemes automatically.

###### Lemma 2.4.

(a) Suppose that $\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\delta\in\Delta}Y_{\delta}\simeq\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\lambda\in\Lambda}Z_{\lambda}$ in $\Ind(\mathsf{Sch})$, where $(Y_{\delta})_{\delta\in\Delta}$ is a direct system of schemes indexed by a countable directed poset $\Delta$, while $(Z_{\lambda})_{\lambda\in\Lambda}$ is a direct system of closed immersions of schemes. Then there exists a countable directed subposet $\Lambda^{\prime}\subset\Lambda$ such that the induced morphism of ind-objects $\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\lambda^{\prime}\in\Lambda^{\prime}}Z_{\lambda^{\prime}}\longrightarrow\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\lambda\in\Lambda}Z_{\lambda}$ is an isomorphism in $\Ind(\mathsf{Sch})$.

(b) Suppose that $\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\delta\in\Delta}Y_{\delta}\simeq\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\lambda\in\Lambda}Z_{\lambda}$ in $\Ind(\mathsf{CSch})$, where $(Y_{\delta})_{\delta\in\Delta}$ is a direct system of concentrated schemes indexed by a countable directed poset $\Delta$, while $(Z_{\lambda})_{\lambda\in\Lambda}$ is a direct system of closed immersions of concentrated schemes. Then there exists a countable directed subposet $\Lambda^{\prime}\subset\Lambda$ such that the induced morphism of ind-objects $\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\lambda^{\prime}\in\Lambda^{\prime}}Z_{\lambda^{\prime}}\longrightarrow\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\lambda\in\Lambda}Z_{\lambda}$ is an isomorphism in $\Ind(\mathsf{CSch})$.

###### Proof.

Quite generally, suppose that $(Y_{\delta})_{\delta\in\Delta}$ is a direct system of objects indexed by a countable directed poset $\Delta$ in a category $\mathsf{K}$, while $(Z_{\lambda})_{\lambda\in\Lambda}$ is a direct system of monomorphisms in $\mathsf{K}$, and there is an isomorphism $\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\delta\in\Delta}Y_{\delta}\simeq\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\lambda\in\Lambda}Z_{\lambda}$ in $\Ind(\mathsf{K})$. Then there exists a countable directed subposet $\Lambda^{\prime}\subset\Lambda$ such that the induced morphism $\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\lambda^{\prime}\in\Lambda^{\prime}}Z_{\lambda^{\prime}}\longrightarrow\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\lambda\in\Lambda}Z_{\lambda}$ is an isomorphism in $\Ind(\mathsf{K})$. Specifically, given an index $\delta\in\Delta$, choose an index $\lambda(\delta)\in\Lambda$ such that the natural morphism $Y_{\delta}\longrightarrow\mathfrak{X}$ factorizes through the natural morphism $Z_{\lambda(\delta)}\longrightarrow\mathfrak{X}$. Then any countable directed subposet $\Lambda^{\prime}\subset\Lambda$ such that for every $\delta\in\Delta$ there exists $\lambda^{\prime}\in\Lambda^{\prime}$ with $\lambda(\delta)\leq\lambda^{\prime}$ in $\Lambda$ has the desired property. Indeed, for any object $W\in\mathsf{K}$, any morphism $W\longrightarrow\mathfrak{X}$ in $\Ind(\mathsf{K})$ factorizes through $Y_{\delta}\longrightarrow\mathfrak{X}$ for some $\delta\in\Delta$, hence also through $Z_{\lambda^{\prime}}\longrightarrow\mathfrak{X}$ for some $\lambda^{\prime}\in\Lambda^{\prime}$. So, setting $\mathfrak{X}^{\prime}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\lambda^{\prime}\in\Lambda^{\prime}}Z_{\lambda^{\prime}}\in\Ind(\mathsf{K})$, the map of sets $\Mor(W,\mathfrak{X}^{\prime})\longrightarrow\Mor(W,\mathfrak{X})$ is surjective. The injectivity of this map follows from the assumption that $(Z_{\lambda})_{\lambda\in\Lambda}$ is a direct system of monomorphisms. ∎

###### Examples 2.5.

The following counterexamples show that the notion of a strict ind-quasi-compact ind-quasi-separated ind-scheme, viewed as an object of $\mathsf{Sets}^{\mathsf{AffSch}^{\mathsf{op}}}$ or $\mathsf{Sets}^{\mathsf{CSch}^{\mathsf{op}}}$, is not as well-behaved as one might hope for.

(1) Let $X=\bigcup_{\gamma\in\Gamma}U_{\gamma}$ be a quasi-separated scheme representable as a union of its quasi-compact open subschemes $U_{\gamma}$ indexed by a directed poset $\Gamma$ such that $U_{\gamma^{\prime}}\varsubsetneq U_{\gamma^{\prime\prime}}$ whenever $\gamma^{\prime}<\gamma^{\prime\prime}\in\Gamma$. Assume further that, for every $\gamma\in\Gamma$, the open subscheme $U_{\gamma}$ is dense in $X$. An example of a separated locally Noetherian scheme $X$ of this kind (of Krull dimension $2$ and with $\Gamma=\mathbb{Z}_{\geq 1}$) can be found in [19, end of Section II.7].

Denote by $\mathfrak{X}\in\mathsf{Sets}^{\mathsf{CSch}^{\mathsf{op}}}$ the functor represented by $X$. Then any morphism into $\mathfrak{X}$ from a quasi-compact quasi-separated scheme $W$ factorizes uniquely as $W\longrightarrow U_{\gamma}\longrightarrow\mathfrak{X}$ for large enough $\gamma\in\Gamma$; hence we have $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}U_{\gamma}$ in $\mathsf{Sets}^{\mathsf{CSch}^{\mathsf{op}}}$. On the other hand, one obviously has $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\Delta}X$, where $\Delta=\{*\}$ denotes the singleton poset. So we have a representation of the functor $\mathfrak{X}\in\mathsf{Sets}^{\mathsf{CSch}^{\mathsf{op}}}$ by a directed diagram of quasi-compact quasi-separated schemes $U_{\gamma}$ (indexed by $\Gamma$), and another representation of $\mathfrak{X}$ by a directed diagram of closed immersions of quasi-separated schemes (indexed by $\Delta$).

However, it is intuitively pretty clear that $\mathfrak{X}$ cannot be represented by a directed diagram of closed immersions of quasi-compact quasi-separated schemes. Indeed, assume for the sake of contradiction that $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\lambda\in\Lambda}Z_{\lambda}$ is such a representation. Pick an index $\gamma_{0}\in\Gamma$. Then the natural morphism $U_{\gamma_{0}}\longrightarrow\mathfrak{X}$ factorizes through the natural morphism $Z_{\lambda_{0}}\longrightarrow\mathfrak{X}$ for some $\lambda_{0}\in\Lambda$. Pick an index $\lambda^{\prime}\geq\lambda_{0}$ in $\Lambda$. Then the natural morphism $Z_{\lambda^{\prime}}\longrightarrow X$ factorizes through the natural morphism $U_{\gamma^{\prime}}\longrightarrow X$ for some $\gamma^{\prime}\in\Gamma$, $\gamma^{\prime}\geq\gamma_{0}$. Now we have a commutative square diagram of morphisms of schemes

with an open immersion $U_{\gamma_{0}}\longrightarrow U_{\gamma^{\prime}}$ and a closed immersion $Z_{\lambda_{0}}\longrightarrow Z_{\lambda^{\prime}}$. The commutativity of the square diagram follows from the fact that $(U_{\gamma})_{\gamma\in\Gamma}$ is a direct system of monomorphisms in $\mathsf{CSch}$.

Arguing similarly to the proof of Corollary 2.3 and using Lemma 2.2(a), we see that $U_{\gamma_{0}}\longrightarrow Z_{\lambda_{0}}$ and $Z_{\lambda^{\prime}}\longrightarrow U_{\gamma^{\prime}}$ are locally closed immersions of schemes. We recall that, by assumption, $U_{\gamma_{0}}$ is dense in $U_{\gamma^{\prime}}$. Hence $Z_{\lambda_{0}}$ is dense in $Z_{\lambda^{\prime}}$; so the closed immersion of schemes $Z_{\lambda_{0}}\longrightarrow Z_{\lambda^{\prime}}$ is bijective (in fact, a homeomorphism of the underlying topological spaces). We have proved that this holds for all $\lambda^{\prime}\geq\lambda_{0}$.

Put $\mu_{0}=\lambda_{0}$, and pick an index $\mu^{\prime}\in\Lambda$, $\mu^{\prime}\geq\mu_{0}$. Then the natural morphism $Z_{\mu_{0}}\longrightarrow X$ factorizes through the natural morphism $U_{\delta_{0}}\longrightarrow X$ for some $\delta_{0}\in\Gamma$, and the natural morphism $Z_{\mu^{\prime}}\longrightarrow X$ factorizes through the natural morphism $U_{\delta^{\prime}}\longrightarrow X$ for some $\delta^{\prime}\in\Gamma$,  $\delta^{\prime}\geq\delta_{0}$. Now we have another commutative square diagram of morphisms of schemes

with an open immersion $U_{\delta_{0}}\longrightarrow U_{\delta^{\prime}}$ and a bijective closed immersion $Z_{\mu_{0}}\longrightarrow Z_{\mu^{\prime}}$. Once again, both $Z_{\mu_{0}}\longrightarrow U_{\delta_{0}}$ and $Z_{\mu^{\prime}}\longrightarrow U_{\delta^{\prime}}$ are locally closed immersions of schemes (but we do not need to use this fact).

It follows that the morphism of schemes $Z_{\mu^{\prime}}\longrightarrow U_{\delta^{\prime}}$ factorizes uniquely through the open immersion $U_{\delta_{0}}\longrightarrow U_{\delta^{\prime}}$. As this holds for all $\mu^{\prime}\geq\mu_{0}$ and $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\mu^{\prime}\geq\mu_{0}}Z_{\mu^{\prime}}$, we arrive to the conclusion that the morphism $U_{\delta_{0}}\longrightarrow\mathfrak{X}$ is an isomorphism; an obvious contradiction.

(2) Let $U$ be an affine scheme with an open subscheme $V\subset U$ that is *not* quasi-compact. Then $V$ can be represented as a union of quasi-compact open subschemes $W_{\gamma}\subset V$ indexed by a directed poset $\Gamma$ such that $W_{\gamma^{\prime}}\subset W_{\gamma^{\prime\prime}}$ whenever $\gamma^{\prime}\leq\gamma^{\prime\prime}\in\Gamma$. Denote by $X$ the scheme obtained by gluing two copies of $U$ along $V$, and by $Y_{\gamma}$ the scheme obtained by gluing two copies of $U$ along $W_{\gamma}$. So the schemes $Y_{\gamma}$ are quasi-separated while the scheme $X$ is *not* quasi-separated. Denote by $\mathsf{Sets}^{\mathsf{CSch}^{\mathsf{op}}}$ the functor represented by $X$. The schemes $Y_{\gamma}$ form a directed diagram indexed by $\Gamma$, with a natural morphism $\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}Y_{\gamma}\longrightarrow\mathfrak{X}$ in $\mathsf{Sets}^{\mathsf{CSch}^{\mathsf{op}}}$.

We claim that the morphism of functors $\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}Y_{\gamma}\longrightarrow\mathfrak{X}$ is an isomorphism in $\mathsf{Sets}^{\mathsf{CSch}^{\mathsf{op}}}$. Indeed, let $Z$ be a quasi-compact quasi-separated scheme, and let $f\colon Z\longrightarrow X$ be a morphism of schemes. Denote by $U^{\prime}$, $U^{\prime\prime}\subset X$ the two copies of $U$ embedded naturally into $X$; so $U^{\prime}\cap U^{\prime\prime}=V\subset X$. Then the open subschemes $f^{-1}(U^{\prime})$ and $f^{-1}(U^{\prime\prime})\subset Z$ are usually *not* quasi-compact. Pick quasi-compact open coverings $f^{-1}(U^{\prime})=\bigcup_{\alpha}T^{\prime}_{\alpha}$ and $f^{-1}(U^{\prime\prime})=\bigcup_{\beta}T^{\prime}_{\beta}$, and put $T_{\alpha,\beta}=T^{\prime}_{\alpha}\cup T^{\prime\prime}_{\beta}\subset Z$. Then $Z=\bigcup_{\alpha,\beta}T_{\alpha,\beta}$ is an open covering of $Z$. As such, it has a finite subcovering; so we have $Z=\bigcup_{i=1}^{m}T_{\alpha_{i},\beta_{i}}$ for some integer $m\geq 0$ and some indices $\alpha_{i}$, $\beta_{i}$.

Now the intersections $T^{\prime}_{\alpha}\cap T^{\prime\prime}_{\beta}\subset Z$ are quasi-compact (since the scheme $Z$ is quasi-separated). Hence there exists an index $\gamma\in\Gamma$ such that for all $1\leq i\leq m$ one has $f(T^{\prime}_{\alpha_{i}}\cap T^{\prime\prime}_{\beta_{i}})\subset W_{\gamma}\subset V=U^{\prime}\cap U^{\prime\prime}$.

Let $T$ be a scheme represented as the union of two open subschemes, $T=T^{\prime}\cup T^{\prime\prime}$. To specify a morphism of schemes $g\colon T\longrightarrow X$ such that $g(T^{\prime})\subset U^{\prime}$ and $g(T^{\prime\prime})\subset U^{\prime\prime}$, it suffices to pinpoint two morphisms $g^{\prime}\colon T^{\prime}\longrightarrow U^{\prime}$ and $g^{\prime\prime}\colon T^{\prime\prime}\longrightarrow U^{\prime\prime}$ that both take the intersection $T^{\prime}\cap T^{\prime\prime}$ into $V=U^{\prime}\cap U^{\prime\prime}\subset X$ and agree on that intersection. Morphisms of schemes $h\colon T^{\prime}\cup T^{\prime\prime}\longrightarrow Y_{\gamma}$ are described similarly, except that the intersection is now $U^{\prime}_{\gamma}\cap U^{\prime\prime}_{\gamma}=W_{\gamma}$, with the obvious notation $U^{\prime}_{\gamma}$ and $U^{\prime\prime}_{\gamma}$ for the two copies of $U$ embedded naturally into $Y_{\gamma}$.

It follows easily that the morphism $Z\longrightarrow X$ factorizes uniquely as $Z\longrightarrow Y_{\gamma}\longrightarrow X$, where the index $\gamma$ satisfies the condition above, and the morphism $h\colon Z\longrightarrow Y_{\gamma}$ satisfies the conditions that $h(T^{\prime}_{\alpha_{i}})\subset U^{\prime}_{\gamma}$ and $h(T^{\prime\prime}_{\beta_{i}})\subset U^{\prime\prime}_{\gamma}$ for all $1\leq i\leq m$.

This shows that the morphism of set-valued functors $\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}Y_{\gamma}\longrightarrow\mathfrak{X}$ is surjective. To prove the injectivity, suppose that we are given an index $\delta\in\Gamma$ and two morphisms of schemes $h_{1}$, $h_{2}\colon Z\longrightarrow Y_{\delta}$ such that the two compositions $Z\rightrightarrows Y_{\delta}\longrightarrow X$ agree. Denote these two equal compositions by $f\colon Z\longrightarrow X$. For every index $\epsilon\geq\delta$, denote the compositions $Z\rightrightarrows Y_{\delta}\longrightarrow Y_{\epsilon}$ by $h_{1,\epsilon}$, $h_{2,\epsilon}\colon Z\longrightarrow Y_{\epsilon}$. Then we have $f^{-1}(U^{\prime})=\bigcup_{\epsilon\geq\delta}h_{1,\epsilon}^{-1}(U^{\prime}_{\epsilon})=\bigcup_{\epsilon\geq\delta}h_{2,\epsilon}^{-1}(U^{\prime}_{\epsilon})$ and $f^{-1}(U^{\prime\prime})=\bigcup_{\epsilon\geq\delta}h_{1,\epsilon}^{-1}(U^{\prime\prime}_{\epsilon})=\bigcup_{\epsilon\geq\delta}h_{2,\epsilon}^{-1}(U^{\prime\prime}_{\epsilon})$.

In the notation above, we have $f^{-1}(U^{\prime})=\bigcup_{\alpha}T^{\prime}_{\alpha}$ and $f^{-1}(U^{\prime\prime})=\bigcup_{\beta}T^{\prime}_{\beta}$, and then $Z=\bigcup_{i=1}^{m}T_{\alpha_{i},\beta_{i}}$ for $T_{\alpha,\beta}=T^{\prime}_{\alpha}\cup T^{\prime\prime}_{\beta}$ and some indices $\alpha_{i}$, $\beta_{i}$, and finally $f(T^{\prime}_{\alpha_{i}}\cap T^{\prime\prime}_{\beta_{i}})\subset W_{\gamma}\subset V=U^{\prime}\cap U^{\prime\prime}$ for all $1\leq i\leq m$ and some $\gamma\in\Gamma$. Let $\epsilon\in\Gamma$ be an index such that $\epsilon\geq\delta$ and $\epsilon\geq\gamma$, and also $T^{\prime}_{\alpha_{i}}\subset h_{1,\epsilon}^{-1}(U^{\prime}_{\epsilon})$, $T^{\prime}_{\alpha_{i}}\subset h_{2,\epsilon}^{-1}(U^{\prime}_{\epsilon})$ and $T^{\prime\prime}_{\beta_{i}}\subset h_{1,\epsilon}^{-1}(U^{\prime\prime}_{\epsilon})$, $T^{\prime\prime}_{\beta_{i}}\subset h_{2,\epsilon}^{-1}(U^{\prime\prime}_{\epsilon})$ for all $1\leq i\leq m$.

We have a natural morphism $Y_{\epsilon}\longrightarrow U$, which factorizes naturally as $Y_{\epsilon}\longrightarrow X\longrightarrow U$. Now let $T$ be a scheme and $g_{1}$, $g_{2}\colon T\rightrightarrows Y_{\epsilon}$ be two morphisms of schemes. To check that $g_{1}=g_{2}$, it suffices to cover $T$ by two open subschemes, $T=T^{\prime}\cup T^{\prime\prime}$, such that $g_{j}(T^{\prime})\subset U^{\prime}_{\epsilon}$ and $g_{j}(T^{\prime\prime})\subset U^{\prime\prime}_{\epsilon}$ for $j=1$, $2$, and the two compositions $T\rightrightarrows Y_{\epsilon}\longrightarrow U$ are equal to each other.

It follows easily, by applying this criterion, that $h_{1,\epsilon}=h_{2,\epsilon}$ for the index $\epsilon\in\Gamma$ chosen as above. This proves that the morphism of set-valued functors $\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}Y_{\gamma}\longrightarrow\mathfrak{X}$ is also injective, as desired.

On the other hand, one obviously has $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\Delta}X$, where $\Delta=\{*\}$ is the singleton poset. Thus we have a representation of the functor $\mathfrak{X}\in\mathsf{Sets}^{\mathsf{CSch}^{\mathsf{op}}}$ by a directed diagram of quasi-compact quasi-separated schemes $Y_{\gamma}$ (indexed by $\Gamma$), and another representation of $\mathfrak{X}$ by a directed diagram of closed immersions of quasi-compact schemes (indexed by $\Delta$). We leave it as an exercise for the reader to check that $\mathfrak{X}$ cannot be represented by a directed diagram of closed immersions of quasi-compact quasi-separated schemes.

Based on the discussion above in this section, for the rest of this paper we will mean by “ind-scheme” an ind-object in the category of concentrated schemes $\mathsf{CSch}$. A “strict ind-scheme” is an ind-scheme representable by a directed diagram of closed immersions of concentrated schemes. An “$\aleph_{0}$-ind-scheme” is an ind-scheme representable by a countable directed diagram of concentrated schemes. By Lemma 2.4(b), any strict $\aleph_{0}$-ind-scheme is representable by a countable directed diagram of closed immersions of concentrated schemes.

We refer to [33, Section 1.2] for a discussion of the issue of uniqueness of a directed diagram of closed immersions of schemes representing a given strict ind-scheme. To give a precise formulation, the arguments in [33, Section 1.2] prove that any isomorphism in $\Ind(\mathsf{CSch})$ or $\Ind(\mathsf{Sch})$ between two ind-schemes represented by directed diagrams of closed immersions of schemes is also an isomorphism of ind-objects in the category of (concentrated or arbitrary) schemes *with closed immersions as morphisms*. No other morphisms of schemes than closed immersions can appear as components of such an isomorphism, the “components” being understood in the sense of the formula (1).

An ind-scheme is said to be *ind-semi-separated* if it is representable by a directed diagram of semi-separated schemes, *ind-affine* if it is representable by a directed diagram of affine schemes, and *ind-Noetherian* if it is representable by a directed diagram of Noetherian schemes. By Corollary 2.3(b,c,e) and the subsequent paragraph, the notions of a strict ind-semi-separated ind-scheme, strict ind-affine ind-scheme, and strict ind-Noetherian ind-scheme are well-behaved, in the sense of the discussion above in this section. So are the notions of a strict ind-semi-separated, strict ind-affine, or strict ind-Noetherian $\aleph_{0}$-ind-scheme, by Lemma 2.4(b).

### 2.2. Finite diagrams and fibered products of ind-schemes

Let $D$ be a finite poset. Given a category $\mathsf{K}$, we denote by $\mathsf{K}^{D}$ the category of $D$-indexed diagrams in $\mathsf{K}$. We are particularly interested in two special cases: for the ordered set of two elements $D=(\bullet\to\bullet)$, the category $\mathsf{K}^{D}$ is the category of morphisms in $\mathsf{K}$; while for the poset $D=(\bullet\rightarrow\bullet\leftarrow\bullet)$, the category $\mathsf{K}^{D}$ is the category of *cospans* in $\mathsf{K}$.

The limits of cospans are called the *pullbacks* or the *fibered products*. We denote the fibered product of a cospan $X\longrightarrow S\longleftarrow Y$ by $X\times_{S}Y$.

###### Proposition 2.6.

Let $\mathsf{K}$ be a category and $D$ be a finite poset. Then the natural functor $\Ind(\mathsf{K}^{D})\longrightarrow\Ind(\mathsf{K})^{D}$ is a category equivalence.

###### Proof.

This is [3, Exposé I, Proposition 8.8.5], [25, page 55], or a special case of [20, Theorem 1.3]. ∎

In particular, by Proposition 2.6, any morphism $\mathfrak{f}\colon\mathfrak{Y}\longrightarrow\mathfrak{X}$ in $\Ind\mathsf{K}$ can be represented by a directed diagram of morphisms $(f_{\xi}\colon Y_{\xi}\to X_{\xi})_{\xi\in\Xi}$ in $\mathsf{K}$, indexed by some directed poset $\Xi$. So we have $\mathfrak{f}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\xi\in\Xi}f_{\xi}$. Given two directed diagrams $(X_{\gamma})_{\gamma\in\Gamma}$ and $(Y_{\delta})_{\delta\in\Delta}$ in $\mathsf{K}$ representing the ind-objects $\mathfrak{X}$ and $\mathfrak{Y}\in\Ind\mathsf{K}$, an explicit construction of a directed poset $\Xi$ and a $\Xi$-indexed diagram of morphisms $(f_{\xi}\colon Y_{\xi}\to X_{\xi})$ in $\mathsf{K}$ representing the morphism $\mathfrak{f}$ can be found, e. g., in [32, Section 9].

The nature of the explicit construction mentioned in the previous paragraph is such that all the objects in the diagrams $(X_{\xi})_{\xi\in\Xi}$ and $(Y_{\xi})_{\xi\in\Xi}$ appear already in the diagrams $(X_{\gamma})_{\gamma\in\Gamma}$ and $(Y_{\delta})_{\delta\in\Delta}$, and all the transition morphisms in the diagrams $(X_{\xi})_{\xi\in\Xi}$ and $(Y_{\xi})_{\xi\in\Xi}$ appear already in the diagrams $(X_{\gamma})_{\gamma\in\Gamma}$ and $(Y_{\delta})_{\delta\in\Delta}$, respectively. If $(X_{\gamma})_{\gamma\in\Gamma}$ and $(Y_{\delta})_{\delta\in\Delta}$ are *countable diagrams of monomorphisms* in $\mathsf{K}$, then so are the diagrams $(X_{\xi})_{\xi\in\Xi}$ and $(Y_{\xi})_{\xi\in\Xi}$.

Furthermore, let $\mathfrak{X}\longrightarrow\mathfrak{S}\longleftarrow\mathfrak{Y}$ be a cospan in $\Ind\mathsf{K}$. By Proposition 2.6, the cospan $\mathfrak{X}\longrightarrow\mathfrak{S}\longleftarrow\mathfrak{Y}$ can be represented by a directed diagram of cospans $(X_{\xi}\rightarrow S_{\xi}\leftarrow Y_{\xi})$ in $\mathsf{K}$, indexed by some directed poset $\Xi$. Given three directed diagrams $(X_{\gamma})_{\gamma\in\Gamma}$, $(Y_{\delta})_{\delta\in\Delta}$, and $(S_{\epsilon})_{\epsilon\in\mathrm{E}}$ in $\mathsf{K}$ representing the ind-objects $\mathfrak{X}$, $\mathfrak{Y}$, and $\mathfrak{S}$, an explicit construction of a directed poset $\Xi$ and a $\Xi$-indexed diagram of cospans $(X_{\xi}\rightarrow S_{\xi}\leftarrow Y_{\xi})$ in $\mathsf{K}$ representing the cospan $\mathfrak{X}\longrightarrow\mathfrak{S}\longleftarrow\mathfrak{Y}$ in $\Ind\mathsf{K}$ can be found, e. g., in [33, Section 1.1].

Once again, all the objects in the diagrams $(X_{\xi})_{\xi\in\Xi}$, $(Y_{\xi})_{\xi\in\Xi}$, and $(S_{\xi})_{\xi\in\Xi}$ appear already in the diagrams $(X_{\gamma})_{\gamma\in\Gamma}$, $(Y_{\delta})_{\delta\in\Delta}$, and $(S_{\epsilon})_{\epsilon\in\mathrm{E}}$, and all the transition morphisms in the diagrams $(X_{\xi})_{\xi\in\Xi}$, $(Y_{\xi})_{\xi\in\Xi}$, and $(S_{\xi})_{\xi\in\Xi}$ appear already in the diagrams $(X_{\gamma})_{\gamma\in\Gamma}$, $(Y_{\delta})_{\delta\in\Delta}$, and $(S_{\epsilon})_{\epsilon\in\mathrm{E}}$, respectively. If $(X_{\gamma})_{\gamma\in\Gamma}$, $(Y_{\delta})_{\delta\in\Delta}$, and $(S_{\epsilon})_{\epsilon\in\mathrm{E}}$ are countable diagrams of monomorphisms in $\mathsf{K}$, then so are the diagrams $(X_{\xi})_{\xi\in\Xi}$, $(Y_{\xi})_{\xi\in\Xi}$, and $(S_{\xi})_{\xi\in\Xi}$.

Now let $\mathsf{K}$ be a category with fibered coproducts. Let $\mathfrak{X}\longrightarrow\mathfrak{S}\longleftarrow\mathfrak{Y}$ be a cospan in $\Ind\mathsf{K}$, represented by a directed diagram of cospans $(X_{\xi}\rightarrow S_{\xi}\leftarrow Y_{\xi})$ in $\mathsf{K}$, indexed by a directed poset $\Xi$. Then one can easily see that the directed diagram $(X_{\xi}\times_{S_{\xi}}Y_{\xi})_{\xi\in\Xi}$ in $\mathsf{K}$ represents the fibered coproduct $\mathfrak{X}\times_{\mathfrak{S}}\mathfrak{Y}$ in $\Ind\mathsf{K}$. It suffices to compute morphisms in $\Ind\mathsf{K}$ by the formula (1) and use the fact that, in the category of sets, the finite limits commute with both the directed limits and the directed colimits. So $\Ind\mathsf{K}$ is a category with fibered coproducts as well.

Recall that the full subcategory of concentrated schemes $\mathsf{CSch}$ is closed under fibered products in $\mathsf{Sch}$  [21, Remark Tag 0816]. Hence the category of concentrated schemes $\mathsf{K}=\mathsf{CSch}$ has fibered products. It follows that the category of (ind-quasi-compact ind-quasi-separated) ind-schemes $\Ind(\mathsf{CSch})$ is a category with fibered products, which can be computed termwise on the cospans of directed diagrams in $\mathsf{CSch}$. Furthermore, the full subcategories of strict ind-schemes and strict $\aleph_{0}$-ind-schemes are closed under fibered products in $\Ind(\mathsf{CSch})$.

### 2.3. Ind-affine ind-schemes

Given a scheme $X$, we denote, as usual, by $\mathcal{O}_{X}$ the structure sheaf of $X$. In particular, for an affine scheme $U$, the notation $R=\mathcal{O}(U)=\mathcal{O}_{U}(U)$ stands for the commutative ring such that $U=\Spec R$.

Following Corollary 2.3(e) and the subsequent paragraph, any strict ind-affine ind-scheme can be represented by a directed diagram of closed immersions of affine schemes. Furthermore, by Lemma 2.4(b), any strict ind-affine $\aleph_{0}$-ind-scheme can be represented by a countable directed diagram of closed immersions of affine schemes. This was already mentioned at the end of Section 2.1.

What are the strict ind-affine ind-schemes? Let $\mathfrak{U}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}U_{\gamma}$ be an ind-affine ind-scheme represented by a directed diagram of closed immersions of affine schemes. So, for every pair of indices $\gamma^{\prime}\leq\gamma^{\prime\prime}\in\Gamma$, the transition map $\mathcal{O}(U_{\gamma^{\prime\prime}})\longrightarrow\mathcal{O}(U_{\gamma^{\prime}})$ is a surjective homomorphism of commutative rings.

Let us say that the ind-affine ind-scheme $\mathfrak{U}$ is *limit-epimorphic* if the projection map $\varprojlim_{\gamma\in\Gamma}\mathcal{O}(U_{\gamma})\longrightarrow\mathcal{O}(U_{\delta})$ is surjective for every index $\delta\in\Gamma$. One can easily see that this property does not depend on the choice of a directed diagram of closed immersions of affine schemes $(U_{\gamma})_{\gamma\in\Gamma}$ representing the given strict ind-affine ind-scheme $\mathfrak{U}$. By the standard property of countable projective limits, any strict ind-affine $\aleph_{0}$-ind-scheme is limit-epimorphic.

###### Lemma 2.7.

The full subcategory of limit-epimorphic strict ind-affine ind-schemes in $\Ind(\mathsf{CSch})$ is naturally anti-equivalent to the category of complete, separated topological commutative rings where open ideals form a base of neighborhoods of zero (with continuous ring homomorphisms as the morphisms). In particular, the full subcategory of strict ind-affine $\aleph_{0}$-ind-schemes in $\Ind(\mathsf{CSch})$ is naturally anti-equivalent to the category of complete, separated topological rings having a countable base of neighborhoods of zero consisting of open ideals.

###### Proof.

This is [5, Section 7.11.2(i)] or [33, Examples 1.6 and the subsequent paragraph]. Another relevant reference is [32, Theorem 9.4(a)].

To spell out some details, the desired equivalence of categories assigns to a limit-epimorphic strict ind-affine ind-scheme $\mathfrak{U}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}U_{\gamma}$ as above the topological commutative ring $\mathfrak{R}=\varprojlim_{\gamma\in\Gamma}\mathcal{O}(U_{\gamma})$ with the topology of projective limit of discrete rings $\mathcal{O}(U_{\gamma})$. The inverse functor assigns to a complete, separated topological commutative ring $\mathfrak{R}$ with a topology base of open ideals the ind-affine ind-scheme $\mathfrak{U}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\mathfrak{I}\subset\mathfrak{R}}\Spec\mathfrak{R}/\mathfrak{I}$. Here $\mathfrak{I}$ ranges the poset of all open ideals $\mathfrak{I}\subset\mathfrak{R}$ (ordered by reverse inclusion), and $\Spec\mathfrak{R}/\mathfrak{I}$ is the spectrum of the discrete commutative ring $\mathfrak{R}/\mathfrak{I}$. ∎

We denote the equivalence of categories from Lemma 2.7 by $\mathfrak{R}=\mathfrak{O}(\mathfrak{U})$ and $\mathfrak{U}=\Spf\mathfrak{R}$ (where $\mathfrak{U}$ and $\mathfrak{R}$ are the ind-affine ind-scheme and the topological ring corresponding to each other under this category equivalence).

### 2.4. Classes of morphisms of ind-schemes

Let $\mathbf{P}$ be a property of morphisms in $\mathsf{CSch}$ that is preserved by the pullbacks in $\mathsf{CSch}$. We will say that a morphism $\mathfrak{f}\colon\mathfrak{Y}\longrightarrow\mathfrak{X}$ in $\Ind(\mathsf{CSch})$ is *lax-ind-$\mathbf{P}$* if $\mathfrak{f}$ can be represented by a directed diagram of morphisms $(f_{\gamma}\colon Y_{\gamma}\to X_{\gamma})_{\gamma\in\Gamma}$ in $\mathsf{CSch}$, i. e., $\mathfrak{f}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}f_{\gamma}$, in such a way that all the morphisms $f_{\gamma}$ have property $\mathbf{P}$  [53, Definition 1.19].

###### Lemma 2.8.

Let $\mathbf{P}$ be a property of morphisms in $\mathsf{CSch}$ that is stable under pullbacks, and let $\mathfrak{X}\in\Ind(\mathsf{CSch})$ be a strict ind-scheme. Then a morphism $\mathfrak{f}\colon\mathfrak{Y}\longrightarrow\mathfrak{X}$ in $\Ind(\mathsf{CSch})$ is lax-ind-$\mathbf{P}$ if and only if $\mathfrak{f}$ can be represented by a directed diagram of morphisms $(f_{\xi}\colon Y_{\xi}\to X_{\xi})_{\xi\in\Xi}$ in $\mathsf{CSch}$, i. e., $\mathfrak{f}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\xi\in\Xi}f_{\xi}$, in such a way that all the morphisms $f_{\xi}$ have property $\mathbf{P}$ *and* all the transition morphisms in the directed diagram $(X_{\xi})_{\xi\in\Xi}$ are closed immersions.

###### Proof.

Let $\mathfrak{f}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}g_{\gamma}$ be a representation of $\mathfrak{f}$ by a directed diagram of morphisms $(g_{\gamma}\colon Y_{\gamma}\to X_{\gamma})_{\gamma\in\Gamma}$ in $\mathsf{CSch}$ such that all the morphisms $g_{\gamma}$ have property $\mathbf{P}$, and let $\mathfrak{X}\simeq\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\delta\in\Delta}X^{\prime}_{\delta}$ be a representation of $\mathfrak{X}$ by a directed diagram of closed immersions in $\mathsf{CSch}$. Put $\mathfrak{X}^{\prime}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\delta\in\Delta}X^{\prime}_{\delta}$; so we have an (iso)morphism of ind-schemes $\mathfrak{X}^{\prime}\longrightarrow\mathfrak{X}$. Following the discussion in Section 2.2 and the explicit constructions of representing direct systems of diagrams in [32, Section 9] and [33, Section 1.1], one can produce a directed poset $\Xi$ and a $\Xi$-indexed direct system of cospans $(Y_{\xi}\rightarrow X_{\xi}\leftarrow X^{\prime}_{\xi})$ in $\mathsf{CSch}$ such that the morphisms $g_{\xi}\colon Y_{\xi}\longrightarrow X_{\xi}$ have property $\mathbf{P}$, the transition morphisms in the direct system $(X^{\prime}_{\xi})_{\xi\in\Xi}$ are closed immersions, $\mathfrak{f}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\xi\in\Xi}g_{\xi}$, and the induced morphism of ind-schemes $\mathfrak{X}^{\prime}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\xi\in\Xi}X^{\prime}_{\xi}\longrightarrow\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\xi\in\Xi}X_{\xi}=\mathfrak{X}$ is our given (iso)morphism. Now we have $\mathfrak{Y}\simeq\mathfrak{X}^{\prime}\times_{\mathfrak{X}}\mathfrak{Y}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\xi\in\Xi}(X^{\prime}_{\xi}\times_{X_{\xi}}\penalty Y_{\xi})$ by the same discussion in Section 2.2. It remains to point out that the induced morphism $f_{\xi}\colon X^{\prime}_{\xi}\times_{X_{\xi}}Y_{\xi}\longrightarrow X^{\prime}_{\xi}$ has property $\mathbf{P}$ as a pullback of the morphism $g_{\xi}$. ∎

More generally, it is clear from the discussion of the fibered products in Section 2.2 that the class of all lax-ind-$\mathbf{P}$ morphism of ind-schemes is closed under pullbacks. In other words, if $\mathfrak{Y}\longrightarrow\mathfrak{X}$ is a lax-ind-$\mathbf{P}$ morphism and $\mathfrak{X}^{\prime}\longrightarrow\mathfrak{X}$ is a morphism in $\Ind(\mathsf{CSch})$, then the pullback $\mathfrak{X}^{\prime}\times_{\mathfrak{X}}\mathfrak{Y}\longrightarrow\mathfrak{X}^{\prime}$ is also a lax-ind-$\mathbf{P}$ morphism. An argument similar to the proof of Lemma 2.8 proves as much.

###### Remark 2.9.

Lemma 2.8 only solves a half of the natural question about the definition of an ind-$\mathbf{P}$ morphism of strict ind-schemes. Let $\mathfrak{X}$ and $\mathfrak{Y}$ be strict ind-schemes, and $\mathfrak{f}\colon\mathfrak{Y}\longrightarrow\mathfrak{X}$ be a lax-ind-$\mathbf{P}$ morphism. Does it follow that that $\mathfrak{f}$ can be represented by a directed diagram of morphisms $(f_{\gamma}\colon Y_{\gamma}\to X_{\gamma})_{\gamma\in\Gamma}$ in $\mathsf{CSch}$ such that all the morphisms $f_{\gamma}$ have property $\mathbf{P}$ and the transition morphisms in *both* the directed diagrams $(X_{\gamma})_{\gamma\in\Gamma}$ and $(Y_{\gamma})_{\gamma\in\Gamma}$ are closed immersions of schemes? We do not know.

For this reason, from now on and for the rest of this paper *we will generally presume all our ind-schemes to be strict*, and all our directed diagrams in $\mathsf{CSch}$ representing ind-schemes to have closed immersions as transition morphisms.

In particular, modifying the definition above, we will say that a morphism $\mathfrak{f}$ of strict ind-concentrated ind-schemes is *ind-$\mathbf{P}$* if it can be represented by a directed diagram of morphisms $(f_{\gamma}\colon Y_{\gamma}\to X_{\gamma})_{\gamma\in\Gamma}$ in $\mathsf{CSch}$ such that all the morphisms $f_{\gamma}$ have property $\mathbf{P}$ and the transition morphisms in both the directed diagrams $(X_{\gamma})_{\gamma\in\Gamma}$ and $(Y_{\gamma})_{\gamma\in\Gamma}$ are closed immersions of schemes.

Let $\mathfrak{f}\colon\mathfrak{Y}\longrightarrow\mathfrak{X}$ be an ind-$\mathbf{P}$ morphism of strict ind-concentrated ind-schemes and $\mathfrak{g}\colon\mathfrak{X}^{\prime}\longrightarrow\mathfrak{X}$ be any morphism of strict ind-concentrated ind-schemes. Then the morphism of strict ind-concentrated ind-schemes $\mathfrak{f}^{\prime}\colon\mathfrak{X}^{\prime}\times_{\mathfrak{X}}\mathfrak{Y}\longrightarrow\mathfrak{X}^{\prime}$ is also ind-$\mathbf{P}$. Indeed, once again arguing as in the proof of Lemma 2.8, it remains to point out that the transition morphisms of schemes $X^{\prime}_{\xi}\times_{X_{\xi}}Y_{\xi}\longrightarrow X^{\prime}_{\upsilon}\times_{X_{\upsilon}}Y_{\upsilon}$ are closed immersions for all $\xi\leq\upsilon\in\Xi$, since the transition morphisms $X^{\prime}_{\xi}\longrightarrow X^{\prime}_{\upsilon}$, $X_{\xi}\longrightarrow X_{\upsilon}$, and $Y_{\xi}\longrightarrow Y_{\upsilon}$ are closed immersions.

Let $\mathfrak{X}$ and $\mathfrak{Y}\in\Ind(\mathsf{CSch})$ be two (ind-concentrated) ind-schemes. One says that a morphism of ind-schemes $\mathfrak{Y}\longrightarrow\mathfrak{X}$ is “representable by concentrated schemes” [53, Lemma 1.7 and Definition 1.8], [33, Section 1.3] if, for any concentrated scheme $T\in\mathsf{CSch}$ and any morphism of ind-schemes $T\longrightarrow\mathfrak{X}$, the fibered product $T\times_{\mathfrak{X}}\mathfrak{Y}$ computed in $\Ind(\mathsf{CSch})$ is an object of the full subcategory $\mathsf{CSch}\subset\Ind(\mathsf{CSch})$ (i. e., a concentrated scheme).

Let $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}X_{\gamma}$ be an ind-scheme represented by a directed diagram in $\mathsf{CSch}$, and let $\mathfrak{f}\colon\mathfrak{Y}\longrightarrow\mathfrak{X}$ be a morphism of ind-schemes that is “representable by (concentrated) schemes”. Put $Y_{\gamma}=X_{\gamma}\times_{\mathfrak{X}}\mathfrak{Y}$, and let $f_{\gamma}\colon Y_{\gamma}\longrightarrow X_{\gamma}$ be the induced morphism of schemes. Then we have $\mathfrak{Y}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}Y_{\gamma}$ and $\mathfrak{f}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}f_{\gamma}$. Clearly, $Y_{\gamma}=X_{\gamma}\times_{X_{\delta}}Y_{\delta}$ for all $\gamma\leq\delta\in\Gamma$.

Conversely, let $\mathfrak{f}\colon\mathfrak{Y}\longrightarrow\mathfrak{X}$ be a morphism of ind-schemes represented by a directed diagram $(f_{\gamma}\colon Y_{\gamma}\to X_{\gamma})_{\gamma\in\Gamma}$ of morphisms in $\mathsf{CSch}$ such that one has $Y_{\gamma}=X_{\gamma}\times_{X_{\delta}}Y_{\delta}$ for all $\gamma\leq\delta\in\Gamma$. Then it follows that $Y_{\gamma}=X_{\gamma}\times_{\mathfrak{X}}\mathfrak{Y}$. For any concentrated scheme $T$ and any morphism of ind-schemes $T\longrightarrow\mathfrak{X}$, there exists an index $\gamma_{0}\in\Gamma$ such that the morphism $T\longrightarrow\mathfrak{X}$ factorizes as $T\longrightarrow X_{\gamma}\longrightarrow\mathfrak{X}$. Then $T\times_{\mathfrak{X}}\mathfrak{Y}=T\times_{X_{\gamma_{0}}}(X_{\gamma_{0}}\times_{\mathfrak{X}}\mathfrak{Y})=T\times_{X_{\gamma_{0}}}Y_{\gamma_{0}}$ is a concentrated scheme, so the morphism $\mathfrak{f}$ is “representable by schemes”.

A morphism of ind-schemes $\mathfrak{f}$ is said to have property $\mathbf{P}$ (as distinguished from ind-$\mathbf{P}$) if $\mathfrak{f}$ is simultaneously ind-$\mathbf{P}$ and “representable by schemes”.

It follows immediately from the definition that the class of all morphisms of ind-schemes that are “representable by (concentrated) schemes” is stable under pullbacks. Hence the class of all morphisms of ind-schemes having property $\mathbf{P}$ is preserved by the pullbacks, too.

###### Lemma 2.10.

Let $\mathbf{P}$ be a property of morphisms in $\mathsf{CSch}$ that is stable under pullbacks. Then a morphism of ind-schemes $\mathfrak{f}\colon\mathfrak{Y}\longrightarrow\mathfrak{X}$ has property $\mathbf{P}$ if and only if, for any concentrated scheme $T$ and any morphism of ind-schemes $T\longrightarrow\mathfrak{X}$, the fibered product $T\times_{\mathfrak{X}}\mathfrak{Y}$ is a concentrated scheme and the induced morphism of schemes $T\times_{\mathfrak{X}}\mathfrak{Y}\longrightarrow T$ has property $\mathbf{P}$.

###### Proof.

The “if” implication follows from the representation of the morphism $\mathfrak{f}$ as $\mathfrak{f}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}f_{\gamma}$ with $f_{\gamma}\colon Y_{\gamma}=X_{\gamma}\times_{\mathfrak{X}}\mathfrak{Y}\longrightarrow X_{\gamma}$, in the notation above.

To prove the “only if”, pick a directed diagram of morphisms of concentrated schemes $(f_{\gamma}\colon Y_{\gamma}\to X_{\gamma})_{\gamma\in\Gamma}$ such that all the morphisms $f_{\gamma}$ have property $\mathbf{P}$ and $\mathfrak{f}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}f_{\gamma}$. Let $T\longrightarrow\mathfrak{X}$ be a morphism into $\mathfrak{X}$ from a concentrated scheme $T$. Then there exists an index $\gamma_{0}\in\Gamma$ such that the morphism $T\longrightarrow\mathfrak{X}$ factorizes as $T\longrightarrow X_{\gamma_{0}}\longrightarrow\mathfrak{X}$. Following the discussion in Section 2.2, we have $T\times_{\mathfrak{X}}\mathfrak{Y}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\geq\gamma_{0}}(T\times_{X_{\gamma}}\penalty Y_{\gamma})$. Since the property $\mathbf{P}$ is stable under pullbacks in $\mathsf{CSch}$, the morphisms of schemes $T\times_{X_{\gamma}}Y_{\gamma}\longrightarrow T$ have property $\mathbf{P}$. By assumption, the morphism of ind-schemes $\mathfrak{f}$ is “representable by schemes”, so we have $T\times_{\mathfrak{X}}\mathfrak{Y}\in\mathsf{CSch}\subset\Ind(\mathsf{CSch})$.

According to the convention of and the definition in Remark 2.9, we assume that the transitions morphisms in the directed diagrams $(X_{\gamma})_{\gamma\in\Gamma}$ and $(Y_{\gamma})_{\gamma\in\Gamma}$ are closed immersions of schemes. Then all the transition morphisms in the directed diagram $(T\times_{X_{\gamma}}\penalty Y_{\gamma})_{\gamma\in\Gamma}$ are closed immersions of schemes, too. Since $T\times_{\mathfrak{X}}\mathfrak{Y}\in\mathsf{CSch}$ and the closed immersions are monomorphisms in $\mathsf{CSch}$, it follows that there exists an index $\gamma\in\Gamma$ for which $T\times_{\mathfrak{X}}\mathfrak{Y}=T\times_{X_{\gamma}}Y_{\gamma}$. Thus the morphism of schemes $T\times_{\mathfrak{X}}\mathfrak{Y}\longrightarrow T$ has property $\mathbf{P}$, as desired. ∎

We have proved that a morphism of ind-schemes $\mathfrak{f}$ has property $\mathbf{P}$ if and only if it can be represented by a directed diagram $(f_{\gamma}\colon Y_{\gamma}\to X_{\gamma})_{\gamma\in\Gamma}$ of morphisms in $\mathsf{CSch}$ such that $Y_{\gamma}=X_{\gamma}\times_{\mathfrak{X}}\mathfrak{Y}$ for all $\gamma\in\Gamma$ (or equivalently, $Y_{\gamma}=X_{\gamma}\times_{X_{\delta}}Y_{\delta}$ for all $\gamma\leq\delta\in\Gamma$) and all the morphisms $f_{\gamma}$ have property $\mathbf{P}$.

In particular, taking $\mathbf{P}$ to be the property of a morphism of schemes to be affine, we obtain the notions of an *affine* and *ind-affine* morphism of ind-schemes, as well as the notion of a *lax-ind-affine* morphism of ind-schemes. Every morphism of ind-affine ind-schemes is ind-affine, but it need not be affine.

Conversely, if $\mathfrak{f}:\mathfrak{V}\longrightarrow\mathfrak{U}$ is a lax-ind-affine morphism of ind-schemes and the ind-scheme $\mathfrak{U}$ is ind-affine, then the ind-scheme $\mathfrak{V}$ is ind-affine, too. Indeed, by Lemma 2.8 we have $\mathfrak{f}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}f_{\gamma}$, where $(f_{\gamma}\colon V_{\gamma}\longrightarrow U_{\gamma})_{\gamma\in\Gamma}$ is a directed diagram of affine morphisms of concentrated schemes and the transition morphisms in the direct directed diagram of schemes $(U_{\gamma})_{\gamma\in\Gamma}$ are closed immersions. By Corollary 2.3(e), all the schemes $U_{\gamma}$ are affine, and it follows that all the schemes $V_{\gamma}$ are affine, too.

Taking $\mathbf{P}$ to be the property of a morphism of schemes to be a closed immersion, we obtain the notions of a *closed immersion* and an *ind-closed immersion* of ind-schemes. In particular, a morphism $Z\longrightarrow\mathfrak{X}$ from a concentrated scheme to an (ind-concentrated) ind-scheme is a closed immersion if and only if there exist a representation of $\mathfrak{X}$ by a directed diagram of (closed immersions of) schemes $(X_{\gamma})_{\gamma\in\Gamma}$, an index $\gamma_{0}\in\Gamma$, and an isomorphism of schemes $Z\simeq X_{\gamma_{0}}$ such that the triangular diagram $Z\simeq X_{\gamma_{0}}\longrightarrow\mathfrak{X}$ is commutative.

A *closed subscheme* $Z\subset\mathfrak{X}$ of an ind-scheme $\mathfrak{X}$ is an equivalence class of pairs (a concentrated scheme $Z$, a closed immersion $Z\longrightarrow\mathfrak{X}$) with respect to the obvious equivalence relation. Specifically, two closed immersions $Z^{\prime}\longrightarrow\mathfrak{X}$ and $Z^{\prime\prime}\longrightarrow\mathfrak{X}$ are said to be equivalent if there exists an isomorphism $Z^{\prime}\simeq Z^{\prime\prime}$ making the triangular diagram $Z^{\prime}\simeq Z^{\prime\prime}\longrightarrow\mathfrak{X}$ commutative.

Given two closed subschemes $Z^{\prime}$ and $Z^{\prime\prime}$ in $\mathfrak{X}$, one writes $Z^{\prime}\subset Z^{\prime\prime}$ if the closed immersion morphism $Z^{\prime}\longrightarrow\mathfrak{X}$ factorizes through the closed immersion morphism $Z^{\prime\prime}\longrightarrow\mathfrak{X}$. If this is the case, then the morphism of schemes $Z^{\prime}\longrightarrow Z^{\prime\prime}$ is a closed immersion.

###### Example 2.11.

Let $k$ be a field and $x$ be a variable. Then the inclusion $i\colon k[x]\longrightarrow k[[x]]$ of the discrete ring of polynomials $k[x]$ into the topological ring of formal power series $k[[x]]$ (with the adic topology on $k[[x]]$) induces, by the anti-equivalence of categories from Lemma 2.7, a morphism of ind-affine ind-schemes $\mathfrak{i}:\Spf k[[x]]\longrightarrow\Spec k[x]$. The morphism of ind-affine ind-schemes $\mathfrak{i}$ is an ind-closed immersion, but *not* a closed immersion. In fact, if an ind-scheme $\mathfrak{X}$ admits a closed immersion (or more generally, a “morphism representable by schemes”) into a concentrated scheme, then $\mathfrak{X}$ is a concentrated scheme.

### 2.5. Open ind-subschemes

In the context of Section 2.4, take $\mathbf{P}$ to be the property of a morphism of schemes to be an open immersion. This produces the notions of an *open immersion* and an *ind-open immersion* of ind-schemes.

###### Example 2.12.

The following counterexample shows that an ind-open immersion of (ind-concentrated) ind-schemes need not be an open immersion. Let $\Xi$ be an infinite set and $(U_{\xi}=\Spec R_{\xi})_{\xi\in\Xi}$ be a family of nonempty affine schemes indexed by $\Xi$, as in Remark 2.1. Following the notation of that remark, put $X=\coprod_{\xi\in\Xi}U_{\xi}$ and $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}\coprod_{\xi\in\gamma}U_{\xi}$, where $\Gamma$ is the directed poset of all finite subsets of $\Xi$. Then the non-quasi-compact scheme $X$ represents the ind-concentrated ind-scheme $\mathfrak{X}$.

Consider the infinite product ring $S=\prod_{\xi\in\Xi}R_{\xi}$ and the affine scheme $V=\Spec S$. Then, for every index $\xi\in\Xi$, the affine scheme $U_{\xi}$ is an open-closed subscheme in the affine scheme $V$; so $V$ is the disjoint/disconnected union of the affine schemes $U_{\xi}$ and $V\setminus U_{\xi}$. It follows that $X$ is an open subscheme in $V$. The natural morphism of ind-schemes $\mathfrak{X}\longrightarrow V$ is an ind-open immersion, but it is not an open immersion in our terminology, as it is not “representable by (concentrated) schemes”.

An *open ind-subscheme* $\mathfrak{U}\subset\mathfrak{X}$ of an ind-scheme $\mathfrak{X}$ is an equivalence class of pairs (an ind-scheme $\mathfrak{U}$, an open immersion $\mathfrak{U}\longrightarrow\mathfrak{X}$) with respect to the obvious equivalence relation. Specifically, two open immersions $\mathfrak{U}^{\prime}\longrightarrow\mathfrak{X}$ and $\mathfrak{U}^{\prime\prime}\longrightarrow\mathfrak{X}$ are said to be equivalent if there exists an isomorphism $\mathfrak{U}^{\prime}\simeq\mathfrak{U}^{\prime\prime}$ making the triangular diagram $\mathfrak{U}^{\prime}\simeq\mathfrak{U}^{\prime\prime}\longrightarrow\mathfrak{X}$ commutative. (Cf. [53, Definition 1.13].)

The inclusion order on the set of all open ind-schemes $\mathfrak{U}\subset\mathfrak{X}$ is also defined in the obvious way. One has $\mathfrak{U}^{\prime}\subset\mathfrak{U}^{\prime\prime}$ if the open immersion $\mathfrak{U}^{\prime}\longrightarrow\mathfrak{X}$ factorizes through the open immersion $\mathfrak{U}^{\prime\prime}\longrightarrow\mathfrak{X}$. In this case, the morphism $\mathfrak{U}^{\prime}\longrightarrow\mathfrak{U}^{\prime\prime}$ is an open immersion of ind-schemes as well.

For any scheme $X$, one can consider its underlying topological space (which we denote also by $X$). Given a (strict ind-concentrated) ind-scheme $\mathfrak{X}$, its underlying topological space $\mathfrak{X}$ is constructed as follows.

Let $(X_{\gamma})_{\gamma\in\Gamma}$ be a directed diagram of (concentrated) schemes and closed immersions of schemes representing $\mathfrak{X}$. Then the topological space $\mathfrak{X}$ is the inductive limit (the union) of the topological spaces $X_{\gamma}$, endowed with the inductive limit topology. So a subset $\mathfrak{V}\subset\mathfrak{X}$ is said to be open if $\mathfrak{V}\cap X_{\gamma}$ is an open subset of $X_{\gamma}$ for every $\gamma\in\Gamma$. Clearly, this definition of the underlying topological space of $\mathfrak{X}$ does not depend on the choice of a directed diagram of closed immersions of schemes representing $\mathfrak{X}$.

Let us say that an open subset $\mathfrak{V}\subset\mathfrak{X}$ is *ind-quasi-compact* if the open subset $\mathfrak{V}\cap X_{\gamma}\subset X_{\gamma}$ is quasi-compact for every $\gamma\in\Gamma$.

###### Lemma 2.13.

For any ind-scheme $\mathfrak{X}$, there is a natural order-preserving bijection between the poset of all open ind-subschemes in $\mathfrak{X}$ and the poset of all ind-quasi-compact open subsets in the underlying topological space of $\mathfrak{X}$, both ordered by inclusion. To any open ind-subscheme $\mathfrak{j}\colon\mathfrak{U}\longrightarrow\mathfrak{X}$, the open subset $\mathfrak{j}(\mathfrak{U})\subset\mathfrak{X}$ of the underlying topological space of $\mathfrak{X}$ is assigned.

###### Proof.

The proof is left to the reader. ∎

###### Remark 2.14.

The underlying topological spaces of affine schemes are quasi-compact, but the underlying topological spaces of ind-affine ind-schemes are *almost never* quasi-compact. A general discussion can be found in [53, Section 1.4]. Let us present one explicit counterexample.

To keep things uncomplicated, let $k$ be a field of cardinality at least $3$. Let $R_{n}=k[x_{1},\dotsc,x_{n}]$,  $n\geq 0$, be the rings of polynomials in $n$ variables over $k$. Then we have the natural isomorphisms of $k$-algebras $R_{n+1}/(x_{n+1})\simeq R_{n}$ taking $x_{i}$ to $x_{i}$ for all $1\leq i\leq n$. This produces a projective system of surjective homomorphisms of commutative rings $R_{0}\longleftarrow R_{1}\longleftarrow R_{2}\longleftarrow\dotsb$. Put $X_{n}=\Spec R_{n}$, and let $X_{0}\longrightarrow X_{1}\longrightarrow X_{2}\longrightarrow\dotsb$ be the corresponding inductive system of closed immersions of affine schemes. Then the underlying topological space of the strict ind-affine $\aleph_{0}$-ind-scheme $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{n\geq 0}X_{n}$ is *not* quasi-compact.

Indeed, let $a$, $b\in k$ be any two different nonzero elements, $a\neq b$,  $a\neq 0\neq b$. Consider the Cartesian power set $F=\{a,b\}^{\mathbb{Z}_{\geq 1}}$. The elements of $F$ are arbitrary functions $\phi\colon\mathbb{Z}_{\geq 1}\longrightarrow\{a,b\}$. Given such a function $\phi$, put $R_{n,\phi}=R_{n}[(x_{1}-\phi(1))^{-1},\dotsc,(x_{n}-\phi(n))^{-1}]$. Here $x_{i}-\phi(i)\in k[x_{i}]\subset R_{n}$ (for $1\leq i\leq n$) is a polynomial of degree $1$. So $X_{n,\phi}=\Spec R_{n,\phi}$ is a principal affine open subscheme of the affine scheme $X_{n}$.

Similarly to the above, we have natural isomorphism of $k$-algebras $R_{n+1,\phi}/(x_{n+1})\simeq R_{n,\phi}$ taking $x_{i}$ to $x_{i}$ for all $1\leq i\leq n$, and the related projective system of surjective homomorphisms of commutative rings $R_{0,\phi}\longleftarrow R_{1,\phi}\longleftarrow R_{2,\phi}\longleftarrow\dotsb$. Let $X_{0,\phi}\longrightarrow X_{1,\phi}\longrightarrow X_{2,\phi}\longrightarrow\dotsb$ be the corresponding inductive system of closed immersions of affine schemes. Then $\mathfrak{X}_{\psi}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{n\geq 0}X_{n,\phi}$ is an open ind-subscheme in $\mathfrak{X}$.

Let $C\subset F$ be any subset such that, for any function $\phi\in F$ and any integer $n\geq 1$, there exists a function $\psi\in C$ for which $\phi(i)=\psi(i)$ for all $1\leq i\leq n$. One can easily make the set $C$ countable, but it cannot be made finite. Now $\mathfrak{X}=\bigcup_{\psi\in C}\mathfrak{X}_{\psi}$ is an infinite open covering of $\mathfrak{X}$ that has no finite subcovering. Indeed, one has $X_{n}=\bigcup_{\psi\in C}X_{n,\psi}$ for every $n\geq 0$, and this open covering of the affine scheme $X_{n}$ has *no* subcovering consisting of fewer than $2^{n}$ open subsets.

Another counterexample of non-quasi-compact strict ind-affine $\aleph_{0}$-ind-scheme is provided by the ind-scheme $\mathfrak{X}$ from Remark 2.1 and Example 2.12.

### 2.6. Ind-affine-finite ind-schemes

Let $\mathfrak{X}$ be a strict ind-concentrated ind-scheme. We will say that the ind-scheme $\mathfrak{X}$ is *ind-affine-finite* if there exists a finite collection of open ind-subschemes $\mathfrak{U}_{1}$, …, $\mathfrak{U}_{N}\subset\mathfrak{X}$ such that the underlying topological space of $\mathfrak{X}$ is the union of the underlying topological spaces of $\mathfrak{U}_{\alpha}$, that is $\mathfrak{X}=\bigcup_{\alpha=1}^{N}\mathfrak{U}_{\alpha}$.

The latter condition can be also expressed in the language of schemes and ind-schemes as follows. In the context of Section 2.4, consider the property $\mathbf{P}$ of a morphism of schemes to be surjective. The class of all surjective morphisms of schemes is closed under pullbacks by [21, Lemma Tag 01S1]. This produces the notions of a *surjective* and an *ind-surjective* morphism of ind-schemes.

Given a finite collection of open ind-subschemes $\mathfrak{U}_{1}$, …, $\mathfrak{U}_{N}\subset\mathfrak{X}$, consider the disjoint/disconnected union of ind-schemes $\mathfrak{U}=\coprod_{\alpha=1}^{N}\mathfrak{U}_{\alpha}$. Then we have a natural morphism of ind-schemes $\mathfrak{U}\longrightarrow\mathfrak{X}$, which is obviously “representable by (concentrated) schemes” (since so are the open immersions $\mathfrak{U}_{\alpha}\longrightarrow\mathfrak{X}$). One has $\mathfrak{X}=\bigcup_{\alpha=1}^{N}\mathfrak{U}_{\alpha}$ if and only if the morphism of ind-schemes $\mathfrak{U}\longrightarrow\mathfrak{X}$ is surjective, or equivalently, ind-surjective.

###### Example 2.15.

Let $\mathfrak{X}$ be an ind-affine-finite ind-scheme and $\mathfrak{f}\colon\mathfrak{Y}\longrightarrow\mathfrak{X}$ be a lax-ind-affine morphism of ind-schemes. (In particular, any ind-affine morphism of ind-schemes is lax-ind-affine.) Then the ind-scheme $\mathfrak{Y}$ is also ind-affine-finite.

Specifically, let $\mathfrak{X}=\bigcup_{\alpha=1}^{N}\mathfrak{U}_{\alpha}$ be a finite ind-affine open covering of $\mathfrak{X}$. Put $\mathfrak{V}_{\alpha}=\mathfrak{U}_{\alpha}\times_{\mathfrak{X}}\mathfrak{Y}$. Following the discussion of the preservation by pullbacks in Section 2.4, the morphisms of ind-schemes $\mathfrak{V}_{\alpha}\longrightarrow\mathfrak{Y}$ are open immersions, while the morphisms $\mathfrak{V}_{\alpha}\longrightarrow\mathfrak{U}_{\alpha}$ are lax-ind-affine. According to the discussion of lax-ind-affine morphisms in Section 2.4, it follows that the ind-schemes $\mathfrak{V}_{\alpha}$ are ind-affine. Finally, one has $\mathfrak{Y}=\bigcup_{\alpha=1}^{N}\mathfrak{V}_{\alpha}$ (e. g., since the classes of surjective and ind-surjective morphisms of ind-schemes are closed under pullbacks according to Section 2.4).

For any two categories $\mathsf{K}$ and $\mathsf{L}$, any functor $F\colon\mathsf{K}\longrightarrow\mathsf{L}$ induces a functor on the categories of ind-objects $\Ind F\colon\Ind\mathsf{K}\longrightarrow\Ind\mathsf{L}$ defined by the obvious rule $(\Ind F)(\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}X_{\gamma})=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}F(X_{\gamma})$. In particular, for any concentrated scheme $X$, the maximal reduced closed subscheme $X_{\mathrm{red}}\subset X$ is a concentrated scheme depending functorially on $X$. Using the construction above, the functor $X\longmapsto X_{\mathrm{red}}\colon\mathsf{CSch}\longrightarrow\mathsf{CSch}$ induces a functor $\Ind(\mathsf{CSch})\longrightarrow\Ind(\mathsf{CSch})$, which we also denote by $\mathfrak{X}\longmapsto\mathfrak{X}_{\mathrm{red}}$.

Clearly, the functor $X\longmapsto X_{\mathrm{red}}$ takes closed immersions of schemes to closed immersions of schemes; hence, for any strict ind-scheme $\mathfrak{X}$, the ind-scheme $\mathfrak{X}_{\mathrm{red}}$ is also strict. Similarly, the functor $\mathfrak{X}\longmapsto\mathfrak{X}_{\mathrm{red}}$ preserves the ind-affineness, ind-semi-separatedness, and ind-Noetherianity of ind-schemes, and takes $\aleph_{0}$-ind-schemes to $\aleph_{0}$-ind-schemes.

In the context of the theory of ind-schemes, a (strict ind-concentrated) ind-scheme $\mathfrak{X}$ is said to be a *formal scheme* if the ind-scheme $\mathfrak{X}_{\mathrm{red}}$ is a concentrated scheme, i. e., $\mathfrak{X}_{\mathrm{red}}\in\mathsf{CSch}\subset\Ind(\mathsf{CSch})$. Given a representation $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}X_{\gamma}$ of $\mathfrak{X}$ by a directed diagram of closed immersions of concentrated schemes $(X_{\gamma})_{\gamma\in\Gamma}$, the ind-scheme $\mathfrak{X}$ is a formal scheme if and only if there exists an index $\gamma_{0}\in\Gamma$ for which the morphism $(X_{\gamma_{0}})_{\mathrm{red}}\longrightarrow\mathfrak{X}_{\mathrm{red}}$ is an isomorphism. Equivalently, the morphisms $X_{\gamma_{0}})_{\mathrm{red}}\longrightarrow(X_{\gamma})_{\mathrm{red}}$ are isomorphisms for all $\gamma\geq\gamma_{0}$. So an ind-scheme is a formal scheme if and only if it can be represented by a directed diagram of *bijective* closed immersions of concentrated schemes.

A *Noetherian formal scheme* is an ind-scheme that is simultaneously an ind-Noetherian ind-scheme and a formal scheme. Similarly, an *affine formal scheme* is an ind-scheme that is simultaneously an ind-affine ind-scheme and a formal scheme. The definition of a *semi-separated* formal scheme is also similar. So a formal scheme is Noetherian if and only if it can be represented by a directed diagram of bijective closed immersions of Noetherian schemes, and similarly for affine/semi-separated formal schemes (by Corollary 2.3(b,c,e) and the subsequent paragraph).

###### Example 2.16.

Any Noetherian formal scheme $\mathfrak{X}$ is ind-affine-finite. Indeed, let $(X_{\gamma})_{\gamma\in\Gamma}$ be a directed diagram of bijective closed immersions of Noetherian schemes representing $\mathfrak{X}$. So we have $(X_{\gamma})_{\mathrm{red}}=X=\mathfrak{X}_{\mathrm{red}}$ for all $\gamma\in\Gamma$.

Let $X=\bigcup_{\alpha=1}^{N}U_{\alpha}$ be a finite affine open covering of the Noetherian scheme $X$. For every index $\gamma\in\Gamma$, the underlying topological space of $X_{\gamma}$ is naturally identified with the underlying topological space of $X$; and $U_{\alpha}$ is an open subset of this topological space. So we have a uniquely defined open subscheme $U_{\alpha,\gamma}\subset X_{\gamma}$ corresponding to this open subset. In other words, $(U_{\alpha,\gamma})_{\mathrm{red}}=U_{\alpha}$. The scheme $U_{\alpha,\gamma}$ is Noetherian, and by [21, Lemma Tag 01YQ] it follows that $U_{\alpha,\gamma}$ is affine.

It remains to put $\mathfrak{U}_{\alpha}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}U_{\alpha,\gamma}$. Then $\mathfrak{U}_{\alpha}$ is an ind-affine open ind-subscheme in $\mathfrak{X}$, and $\mathfrak{X}=\bigcup_{\alpha=1}^{N}\mathfrak{U}_{\alpha}$.

###### Remark 2.17.

A strict ind-quasi-compact ind-(quasi)-separated $\aleph_{0}$-ind-scheme *need not* be ind-affine-finite. Indeed, let $\mathfrak{X}=\bigcup_{\alpha=1}^{N}\mathfrak{U}_{\alpha}$ be an ind-affine-finite strict ind-concentrated ind-scheme, covered by $N$ ind-affine open ind-subschemes $\mathfrak{U}_{\alpha}$. Let $Z\subset\mathfrak{X}$ be a closed subscheme. Then the schemes $Z\times_{\mathfrak{X}}\mathfrak{U}_{\alpha}$ are affine as closed subschemes in the ind-affine ind-schemes $\mathfrak{U}_{\alpha}$. So $Z=\bigcup_{\alpha}(Z\times_{\mathfrak{X}}\mathfrak{U}_{\alpha})$ is an affine open covering of $Z$ by $N$ affine open subschemes. Thus the minimal number of covering open affines for closed subschemes $Z\subset\mathfrak{X}$ is uniformly bounded by one constant $N$ common for all the closed subschemes $Z\subset\mathfrak{X}$.

For a specific counterexample, let $k$ be a field and $V=k^{(\omega)}$ be a $k$-vector space of countably infinite dimension. Then the projectization $\mathfrak{P}(V)$ is a strict ind-quasi-compact ind-separated $\aleph_{0}$-ind-scheme such that, for every field extension $K/k$, the $K$-points of $\mathfrak{P}(V)$ correspond bijectively to one-dimensional vector subspaces in the $K$-vector space $K\otimes_{k}V$. Simply put, $\mathfrak{P}(V)$ is the ind-scheme represented by the sequence of standard coordinate closed immersions of projective spaces of increasing dimension $\Spec k=\mathbb{P}^{0}_{k}\longrightarrow\mathbb{P}^{1}_{k}\longrightarrow\mathbb{P}^{2}_{k}\longrightarrow\dotsb$. We refer to [53, Example 1.3(2)] or [33, Section 11.2] for a more detailed and formal definition of the ind-scheme $\mathfrak{P}(V)$.

Now the $n$-dimensional projective space $\mathbb{P}^{n}_{k}$ over $k$ cannot be covered by less than $n+1$ open affines. Indeed, for any quasi-compact semi-separated scheme $Z$ covered by $n$ open affines and every quasi-coherent sheaf $\mathcal{M}$ on $Z$ one has $H^{i}(Z,\mathcal{M})=0$ for all $i\geq n$, since the sheaf cohomology $H^{*}(Z,\mathcal{M})$ can be computed by the finite Čech complex [21, Lemmas Tags 01XD and 01FM], which vanishes in the cohomological degrees $\geq n$. On the other hand, one has $H^{n}(\mathbb{P}^{n}_{k},\mathcal{O}(-n-1))=k\neq 0$  [21, Lemma Tag 01XT]. For every integer $n\geq 0$, the scheme $\mathbb{P}^{n}_{k}$ is a closed subscheme of $\mathfrak{P}(V)$. Hence the ind-scheme $\mathfrak{P}(V)$ is *not* ind-affine-finite.

### 2.7. Reasonable ind-schemes

Let $X$ be a concentrated scheme. A quasi-coherent sheaf $\mathcal{M}$ on $X$ is said to be (*locally*) *finitely generated* if, for every affine open subscheme $U\subset X$, the $\mathcal{O}_{X}(U)$-module $\mathcal{M}(U)$ is finitely generated. It suffices to check this condition for affine open subschemes $U\subset X$ belonging to any chosen affine open covering of $X$ (see, e. g., [46, Lemma 3.1(a)]).

Simply put, a quasi-coherent sheaf $\mathcal{M}$ on $X$ is finitely generated if and only if, as a sheaf of $\mathcal{O}_{X}$-modules, it is generated by a finite set of local sections.

Let $i\colon Z\longrightarrow X$ be a closed immersion of concentrated schemes, and let $\mathcal{I}\subset\mathfrak{O}_{X}$ be the corresponding quasi-coherent sheaf of ideals on $X$. Following the terminology of [5, Sections 7.11.1 and 7.11.4] and [33, Section 2.1], we say that the closed immersion morphism $i$ is *reasonable* if the quasi-coherent sheaf $\mathcal{I}$ on $X$ is finitely generated. If this is the case, $Z$ is also said to be a *reasonable closed subscheme* in $X$.

Let $\mathfrak{X}$ be a (strict ind-concentrated) ind-scheme. A closed subscheme $Z\subset\mathfrak{X}$ is said to be *reasonable* if, for every closed subscheme $Y\subset\mathfrak{X}$ such that $Z\subset Y$, the closed subscheme $Z$ is reasonable in $Y$. Given a representation of $\mathfrak{X}$ by a directed diagram of closed immersions of concentrated schemes $(X_{\gamma})_{\gamma\in\Gamma}$, a closed subscheme $Z\subset\mathfrak{X}$ is reasonable if and only if, for every index $\gamma\in\Gamma$ such that $Z\subset X_{\gamma}$, the closed subscheme $Z$ is reasonable in $X_{\gamma}$  [33, Section 2.1].

An ind-scheme $\mathfrak{X}$ is said to be *reasonable* if it is a filtered inductive limit of its reasonable closed subschemes. Equivalently, $\mathfrak{X}$ is reasonable if and only if it can be represented by a directed diagram $(X_{\gamma})_{\gamma\in\Gamma}$ of reasonable closed immersions of concentrated schemes $X_{\gamma}$.

###### Example 2.18.

On a Noetherian scheme $X$, any quasi-coherent sheaf of ideals is locally finitely generated (and in fact, coherent). Therefore, any strict ind-Noetherian ind-scheme is reasonable. Moreover, any closed subscheme of an ind-Noetherian ind-scheme is reasonable [33, Section 4.2].

###### Example 2.19.

Let $\mathfrak{Y}\longrightarrow\mathfrak{X}$ be a morphism of ind-schemes that is “representable by (concentrated) schemes”. Assume that the ind-scheme $\mathfrak{X}$ is reasonable. Then the ind-scheme $\mathfrak{Y}$ is reasonable as well [33, Section 2.1].

## 3. Flat and Very Flat Pro-Quasi-Coherent Pro-Sheaves

Following the conventions of the end of Section 2.1 and Remark 2.9, for the rest of this paper an *ind-scheme* means an object of $\Ind(\mathsf{CSch})$ represented by a directed diagram of closed immersions of concentrated schemes.

According to the discussion in [5, Sections 7.11.3–4], there are two kinds of quasi-coherent sheaf-type objects over an ind-scheme. In the terminology of [33, Chapters 2–3], they are called the *quasi-coherent torsion sheaves* and the *pro-quasi-coherent pro-sheaves*. In this paper, we only deal with pro-quasi-coherent pro-sheaves.

### 3.1. Flat pro-quasi-coherent pro-sheaves

Following the discussion in [5, Section 7.11.3] and [33, Examples 3.1 and 3.8(1)], the category of arbitrary pro-quasi-coherent pro-sheaves on an ind-scheme is usually *not* abelian and generally *not* well-behaved homologically. The category of *flat* pro-quasi-coherent pro-sheaves is a well-behaved exact category (in the sense of Quillen [7]). For this reason, we restrict ourselves to flat pro-quasi-coherent pro-sheaves in this paper. We suggest the survey paper [7] as the reference source on exact categories.

Given a scheme $X$, we denote by $X{\operatorname{\mathsf{--Qcoh}}}$ the Grothendieck abelian category of quasi-coherent sheaves on $X$. A quasi-coherent sheaf $\mathcal{F}$ on $X$ is said to be *flat* if, for every affine open subscheme $U\subset X$, the $\mathcal{O}_{X}(U)$-module $\mathcal{F}(U)$ is flat. It suffices to check this condition for affine open subschemes $U\subset X$ belonging to any chosen affine open covering of $X$. The notation $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}\subset X{\operatorname{\mathsf{--Qcoh}}}$ stands for the full subcategory of flat quasi-coherent sheaves in $X{\operatorname{\mathsf{--Qcoh}}}$. The full subcategory $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ is closed under extensions, kernels of epimorphisms, infinite coproducts, and directed colimits in $X{\operatorname{\mathsf{--Qcoh}}}$; so $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ inherits an exact category structure from the abelian exact structure of $X{\operatorname{\mathsf{--Qcoh}}}$.

For every morphism of concentrated schemes $f\colon Y\longrightarrow X$, we have a pair of adjoint functors of *direct image* $f_{*}\colon Y{\operatorname{\mathsf{--Qcoh}}}\longrightarrow X{\operatorname{\mathsf{--Qcoh}}}$ and *inverse image* $f^{*}\colon X{\operatorname{\mathsf{--Qcoh}}}\longrightarrow Y{\operatorname{\mathsf{--Qcoh}}}$. The inverse image functor $f^{*}$ is left adjoint to the direct image functor $f_{*}$. The inverse image functor $f^{*}$ always takes flat quasi-coherent sheaves on $X$ to flat quasi-coherent sheaves on $Y$. The resulting functor $f^{*}\colon X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}\longrightarrow Y{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ is exact (as a functor of exact categories).

Let $\mathfrak{X}$ be a (strict ind-concentrated) ind-scheme. A *flat pro-quasi-coherent pro-sheaf* $\mathscr{F}$ on $\mathfrak{X}$ is the following set of data:

- (i) to every closed subscheme $Z\subset\mathfrak{X}$, a flat quasi-coherent sheaf $\mathscr{F}^{(Z)}$ on $Z$ is assigned;

- (ii) to every pair of closed subschemes $Z\subset Y$ in $\mathfrak{X}$ with the closed immersion morphism $i_{ZY}\colon Z\longrightarrow Y$, an isomorphism of flat quasi-coherent sheaves $i_{ZY}^{*}\mathscr{F}^{(Y)}\simeq\mathscr{F}^{(Z)}$ on $Z$ is assigned.

The following compatibility axiom for triples of closed subschemes is imposed:

- (iii) for every triple of closed subschemes $W\subset Z\subset Y$ in $\mathfrak{X}$, the triangular diagram $i_{WY}^{*}\mathscr{F}^{(Y)}\longrightarrow i_{WZ}^{*}\mathscr{F}^{(Z)}\longrightarrow\mathscr{F}^{(W)}$ of isomorphisms in $W{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ is commutative.

Let $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}X_{\gamma}$ be a representation of $\mathfrak{X}$ by a directed diagram of closed immersions of concentrated schemes. Then, in order to define a flat pro-quasi-coherent pro-sheaf $\mathscr{F}$ on $\mathfrak{X}$, it suffices to specify flat pro-quasi-coherent pro-sheaves $\mathscr{F}^{(\gamma)}=\mathscr{F}^{(X_{\gamma})}$ on the closed subschemes $X_{\gamma}\subset\mathfrak{X}$ for all indices $\gamma\in\Gamma$, together with isomorphisms $i^{*}_{\gamma\delta}\mathscr{F}^{(\delta)}\simeq\mathscr{F}^{(\gamma)}$ for all pair of indices $\gamma\leq\delta\in\Gamma$. Here the notation is $i_{\gamma\delta}=i_{X_{\gamma}X_{\delta}}\colon X_{\gamma}\longrightarrow X_{\delta}$. Assuming that the compatibility axiom (iii) is satisfied for all triples of closed subschemes $W=X_{\beta}$, $Z=X_{\gamma}$, and $Y=X_{\delta}$ with $\beta\leq\gamma\leq\delta\in\Gamma$, such a datum of quasi-coherent sheaves $\mathscr{F}^{(\gamma)}$ and related isomorphisms $i^{*}_{\gamma\delta}\mathscr{F}^{(\delta)}\simeq\mathscr{F}^{(\gamma)}$ can be extended to a flat pro-quasi-coherent pro-sheaf $\mathscr{F}$ on $\mathfrak{X}$ in a unique way. The flat quasi-coherent sheaves $\mathscr{F}^{(Z)}$ for all other closed subschemes $Z\subset\mathfrak{X}$ together with the related isomorphisms (ii) can be uniquely recovered in such a way that the compatibility axoim (iii) is satisfied for all $W\subset Z\subset Y\subset\mathfrak{X}$.

Morphisms of flat pro-quasi-coherent pro-sheaves on $\mathfrak{X}$ are defined in the obvious way. We denote the additive category of flat pro-quasi-coherent pro-sheaves on an ind-scheme $\mathfrak{X}$ by $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$.

A short sequence of flat pro-quasi-coherent pro-sheaves $0\longrightarrow\mathscr{F}\longrightarrow\mathscr{G}\longrightarrow\mathscr{H}\longrightarrow 0$ on $\mathfrak{X}$ is said to be (*admissible*) *exact* if the short sequence of flat quasi-coherent sheaves $0\longrightarrow\mathscr{F}^{(Z)}\longrightarrow\mathscr{G}^{(Z)}\longrightarrow\mathscr{H}^{(Z)}\longrightarrow 0$ is exact in $Z{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ for every closed subscheme $Z\subset\mathfrak{X}$. Given a directed diagram of closed immersions of concentrated schemes $(X_{\gamma})_{\gamma\in\Gamma}$ representing the ind-scheme $\mathfrak{X}$, it suffices to check the latter exactness condition for the closed subschemes $Z=X_{\gamma}\subset\mathfrak{X}$,  $\gamma\in\Gamma$.

The class of short exact sequences defined in the previous paragraph defines an exact category structure on the additive category $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ of flat pro-quasi-coherent pro-sheaves on $\mathfrak{X}$  [33, Proposition 3.5]. The fact that the inverse image functors $i_{ZY}^{*}\colon Y{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}\longrightarrow X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ are exact plays a crucial role here.

All set-indexed coproducts and directed colimits exist in the additive category $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$. Given a infinite family $(\mathscr{F}_{\xi})_{\xi\in\Xi}$ of flat pro-quasi-coherent pro-sheaves on $\mathfrak{X}$, indexed by some set $\Xi$, the coproduct $\mathscr{G}=\coprod_{\xi\in\Xi}\mathscr{F}_{\xi}$ is constructed by the obvious rule $\mathscr{G}^{(Z)}=\coprod_{\xi\in\Xi}\mathscr{F}_{\xi}^{(Z)}$ for all closed subschemes $Z\subset\mathfrak{X}$. Similarly, given a directed diagram $(\mathscr{F}_{\upsilon})_{\upsilon\in\Upsilon}$ of flat pro-quasi-coherent pro-sheaves on $\mathfrak{X}$, indexed by some directed poset $\Upsilon$, the directed colimit $\mathscr{G}=\varinjlim_{\upsilon\in\Upsilon}\mathscr{F}_{\upsilon}$ is constructed by the obvious rule $\mathscr{G}^{(Z)}=\varinjlim_{\upsilon\in\Upsilon}\mathscr{F}_{\upsilon}^{(Z)}$ for all closed subschemes $Z\subset\mathfrak{X}$  [33, Section 3.5].

In other words, the functors $\mathscr{F}\longmapsto\mathscr{F}^{(Z)}\colon\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}\longrightarrow Z{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ preserve coproducts and directed colimits for all closed subschemes $Z\subset\mathfrak{X}$. The functors of directed colimit are exact in the exact category $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$; in particular, this applies to the infinite coproduct functors.

###### Example 3.1.

Let $\mathfrak{U}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}U_{\gamma}$ be a strict ind-affine $\aleph_{0}$-ind-scheme represented by a countable directed diagram of closed immersions of affine schemes. Let $\mathfrak{R}=\varprojlim_{\gamma\in\Gamma}\mathcal{O}(U_{\gamma})$ be the corresponding complete, separated topological commutative ring with a countable base of neighborhoods of zero consisting of open ideals, as per Lemma 2.7. In this case, the exact category of flat pro-quasi-coherent pro-sheaves $\mathfrak{U}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ is naturally embedded into an abelian category, which is called the category of *$\mathfrak{R}$-contramodules* and denoted by $\mathfrak{R}{\operatorname{\mathsf{--Contra}}}$.

We skip the definition and introductory discussion of contramodules over a topological ring, which can be found in the papers [42, Sections 1.1–1.2 and 5], [44, Sections 6–7], [31, Section 2], [35, Section 7], or [39, Section 3]. For any complete, separated topological associative rings with a countable base of neighborhoods of zero consisting of open right ideals, the category of left $\mathfrak{R}$-contramodules $\mathfrak{R}{\operatorname{\mathsf{--Contra}}}$ is a locally $\aleph_{1}$-presentable (in the sense of [1, Definition 1.17 and Theorem 1.20]) abelian category with enough projective objects.

The relevant full exact subcategory in $\mathfrak{R}{\operatorname{\mathsf{--Contra}}}$ is the full subcategory of *flat* $\mathfrak{R}$-contramodules $\mathfrak{R}{\operatorname{\mathsf{--Contra}}}_{\mathsf{fl}}\subset\mathfrak{R}{\operatorname{\mathsf{--Contra}}}$  [29, Section E.1], [42, Sections 6–7], [31, Section 3], [35, Section 8]. A relevant description of the category of flat contramodules over a topological associative ring with a countable base of two-sided ideals can be found in [35, Lemma 8.6(b)] (see also [35, Lemma 8.4] for background results providing the description of the exact category structure on $\mathfrak{R}{\operatorname{\mathsf{--Contra}}}_{\mathsf{fl}}$).

In the context of an ind-affine $\aleph_{0}$-ind-scheme $\mathfrak{U}$ and the corresponding topological ring $\mathfrak{R}=\mathfrak{O}(\mathfrak{U})$, $\mathfrak{U}=\Spf\mathfrak{R}$, there is a natural equivalence of exact categories

$$\mathfrak{U}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}\simeq\mathfrak{R}{\operatorname{\mathsf{--Contra}}}_{\mathsf{fl}}.$$

To a flat pro-quasi-coherent pro-sheaf $\mathscr{F}$ on $\mathfrak{U}$, the flat $\mathfrak{R}$-contramodule $\mathfrak{F}=\varprojlim_{\gamma\in\Gamma}\mathscr{F}^{(U_{\gamma})}(U_{\gamma})$ is assigned. To a flat $\mathfrak{R}$-contramodule $\mathfrak{F}$, the flat pro-quasi-coherent pro-sheaf $\mathscr{F}$ with the quasi-coherent sheaf $\mathscr{F}^{(U_{\gamma})}$ on $U_{\gamma}$ corresponding to the $\mathcal{O}(U_{\gamma})$-module $\mathcal{O}(U_{\gamma})\odot_{\mathfrak{R}}\mathfrak{F}=\mathfrak{F}/(\mathfrak{I}_{\gamma}\rightthreetimes\mathfrak{F})$ is assigned [33, Examples 3.8(1–2)]. Here $\mathfrak{I}_{\gamma}\subset\mathfrak{R}$ is the open kernel ideal of the natural surjective ring homomorphism $\mathfrak{R}\longrightarrow\mathcal{O}(U_{\gamma})$; so $\mathcal{O}(U_{\gamma})\simeq\mathfrak{R}/\mathfrak{I}_{\gamma}$. See the references above for the explanations of the notation $\odot_{\mathfrak{R}}$ (for the *contratensor product* over $\mathfrak{R}$) and $\mathfrak{I}\rightthreetimes\mathfrak{F}\subset\mathfrak{F}$.

It is also worth noticing that the full subcategory of flat contramodules $\mathfrak{R}{\operatorname{\mathsf{--Contra}}}_{\mathsf{fl}}$ is closed under directed colimits (as well as extensions and kernels of epimorphisms) in the locally presentable abelian category $\mathfrak{R}{\operatorname{\mathsf{--Contra}}}$. So the directed colimits in $\mathfrak{U}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ agree with those in $\mathfrak{R}{\operatorname{\mathsf{--Contra}}}_{\mathsf{fl}}$ and in $\mathfrak{R}{\operatorname{\mathsf{--Contra}}}$.

### 3.2. Inverse and direct images

Let $\mathfrak{f}\colon\mathfrak{Y}\longrightarrow\mathfrak{X}$ be a morphism of ind-schemes. For any closed subscheme $W\subset\mathfrak{Y}$, there exists a closed subscheme $Z\subset\mathfrak{X}$ such that the composition $W\longrightarrow\mathfrak{Y}\longrightarrow\mathfrak{X}$ factorizes (always uniquely) as $W\longrightarrow Z\longrightarrow\mathfrak{X}$. So we have a commutative square diagram of morphisms of schemes and ind-schemes

$$\begin{gathered}\lx@xy@svg{\hbox{\raise 2.5pt\hbox{\kern 23.50371pt\hbox{\ignorespaces\ignorespaces\ignorespaces\hbox{\vtop{\halign{\entry@#!@&&\entry@@#!@\cr&\cr&\crcr}}}\ignorespaces{\hbox{\kern-8.41667pt\raise 0.0pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\hbox{\kern 3.0pt\raise-2.5pt\hbox{\(\textstyle{W\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces}\)}}}}}}}\ignorespaces\ignorespaces\ignorespaces\ignorespaces{\hbox{\kern 8.41667pt\raise 0.0pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\lx@xy@tip{1}\lx@xy@tip{-1}}}}}}{\hbox{\lx@xy@droprule}}\ignorespaces{\hbox{\kern 32.41667pt\raise 0.0pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\lx@xy@tip{1}\lx@xy@tip{-1}}}}}}{\hbox{\lx@xy@droprule}}{\hbox{\lx@xy@droprule}}\ignorespaces\ignorespaces\ignorespaces\ignorespaces{}{\hbox{\lx@xy@droprule}}\ignorespaces\ignorespaces\ignorespaces{\hbox{\kern-23.50371pt\raise-15.66666pt\hbox{{}\hbox{\kern 0.0pt\raise 0.0pt\hbox{\hbox{\kern 3.0pt\hbox{\hbox{\kern 0.0pt\raise-1.75pt\hbox{\(\scriptstyle{f_{WZ}}\)}}}\kern 3.0pt}}}}}}\ignorespaces{\hbox{\kern 0.0pt\raise-24.0pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\lx@xy@tip{1}\lx@xy@tip{-1}}}}}}{\hbox{\lx@xy@droprule}}{\hbox{\lx@xy@droprule}}{\hbox{\kern 32.41667pt\raise 0.0pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\hbox{\kern 3.0pt\raise-2.5pt\hbox{\(\textstyle{\mathfrak{Y}\ignorespaces\ignorespaces\ignorespaces\ignorespaces}\)}}}}}}}\ignorespaces\ignorespaces\ignorespaces\ignorespaces{}{\hbox{\lx@xy@droprule}}\ignorespaces\ignorespaces\ignorespaces{\hbox{\kern 39.16667pt\raise-15.66666pt\hbox{{}\hbox{\kern 0.0pt\raise 0.0pt\hbox{\hbox{\kern 3.0pt\hbox{\hbox{\kern 0.0pt\raise-2.43056pt\hbox{\(\scriptstyle{\mathfrak{f}}\)}}}\kern 3.0pt}}}}}}\ignorespaces{\hbox{\kern 39.16667pt\raise-24.0pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\lx@xy@tip{1}\lx@xy@tip{-1}}}}}}{\hbox{\lx@xy@droprule}}{\hbox{\lx@xy@droprule}}{\hbox{\kern-6.77083pt\raise-31.33331pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\hbox{\kern 3.0pt\raise-2.5pt\hbox{\(\textstyle{Z\ignorespaces\ignorespaces\ignorespaces\ignorespaces}\)}}}}}}}\ignorespaces\ignorespaces\ignorespaces\ignorespaces{\hbox{\kern 6.77084pt\raise-31.33331pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\lx@xy@tip{1}\lx@xy@tip{-1}}}}}}{\hbox{\lx@xy@droprule}}\ignorespaces{\hbox{\kern 32.41667pt\raise-31.33331pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\lx@xy@tip{1}\lx@xy@tip{-1}}}}}}{\hbox{\lx@xy@droprule}}{\hbox{\lx@xy@droprule}}{\hbox{\kern 32.41667pt\raise-31.33331pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\hbox{\kern 3.0pt\raise-2.5pt\hbox{\(\textstyle{\mathfrak{X}}\)}}}}}}}\ignorespaces}}}}\ignorespaces\end{gathered}$$

with the horizontal arrows with tails showing closed immersion morphisms.

Let $\mathscr{F}$ be a flat pro-quasi-coherent pro-sheaf on $\mathfrak{X}$. Then, with the notation of the diagram (2), the rule $(\mathfrak{f}^{*}\mathscr{F})^{(W)}=f_{WZ}^{*}(\mathscr{F}^{(Z)})$ defines a flat pro-quasi-coherent pro-sheaf $\mathfrak{f}^{*}\mathscr{F}$ on $\mathfrak{Y}$. The resulting functor

$$\mathfrak{f}^{*}\colon\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}\mskip 1.5mu\relbar\joinrel\relbar\joinrel\rightarrow\mskip 1.5mu\mathfrak{Y}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$$

is called the functor of *inverse image* of flat pro-quasi-coherent pro-sheaves. For any morphism of ind-schemes $\mathfrak{f}$, the inverse image functor $\mathfrak{f}^{*}$  (3) is exact (as a functor of exact categories).

In particular, if $\mathfrak{i}\colon Z\longrightarrow\mathfrak{X}$ is a closed immersion of a concentrated scheme $Z$ into an ind-scheme $\mathfrak{X}$, then for any flat pro-quasi-coherent pro-sheaf $\mathscr{F}$ on $\mathfrak{X}$ one has $\mathfrak{i}^{*}\mathscr{F}=\mathscr{F}^{(Z)}$.

A morphism of schemes $f\colon Y\longrightarrow X$ is said to be *flat* if, for every pair of affine open subschemes $V\subset Y$ and $U\subset X$ such that $f(V)\subset U$, the related homomorphism of commutative rings $\mathcal{O}_{X}(U)\longrightarrow\mathcal{O}_{Y}(V)$ makes $\mathcal{O}_{Y}(V)$ a flat $\mathcal{O}_{X}(U)$-module. Given two of affine open coverings $Y=\bigcup_{\alpha}V_{\alpha}$ and $X=\bigcup_{\alpha}U_{\alpha}$ of the schemes $Y$ and $X$, indexed by the same set of indices $\{\alpha\}$ and such that $f(V_{\alpha})\subset U_{\alpha}$ for all $\alpha$, it suffices to check the flatness condition above for the ring homomorphisms $\mathcal{O}_{X}(U_{\alpha})\longrightarrow\mathcal{O}_{Y}(V_{\alpha})$  [21, Lemma Tag 01U5]. The class of all flat morphisms of schemes is closed under pullbacks [21, Lemma Tag 01U9].

For any flat affine morphism of schemes $f\colon Y\longrightarrow X$, the direct image functor $f_{*}$ takes flat quasi-coherent sheaves on $Y$ to flat quasi-coherent sheaves on $X$. The resulting functor $f_{*}\colon Y{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}\longrightarrow X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ is exact (as a functor of exact categories).

In the context of Section 2.4, take $\mathbf{P}$ to be the property of a morphism of schemes to be flat. This produces the notions of a *flat* and an *ind-flat* morphism of ind-schemes.

Let $\mathfrak{f}\colon\mathfrak{Y}\longrightarrow\mathfrak{X}$ be a flat affine morphism of ind-schemes. Then, for every closed subscheme $Z\subset\mathfrak{X}$, the ind-scheme $W=Z\times_{\mathfrak{X}}\mathfrak{Y}$ is a concentrated scheme, and the induced morphism of schemes $f_{Z}\colon W\longrightarrow Z$ is flat and affine (while the morphism $W\longrightarrow\mathfrak{Y}$ is a closed immersion). We have a pullback diagram of morphisms of schemes and ind-schemes

$$\begin{gathered}\lx@xy@svg{\hbox{\raise 2.5pt\hbox{\kern 16.2397pt\hbox{\ignorespaces\ignorespaces\ignorespaces\hbox{\vtop{\halign{\entry@#!@&&\entry@@#!@\cr&\cr&\crcr}}}\ignorespaces{\hbox{\kern-8.41667pt\raise 0.0pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\hbox{\kern 3.0pt\raise-2.5pt\hbox{\(\textstyle{W\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces}\)}}}}}}}\ignorespaces\ignorespaces\ignorespaces\ignorespaces{\hbox{\kern 8.41667pt\raise 0.0pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\lx@xy@tip{1}\lx@xy@tip{-1}}}}}}{\hbox{\lx@xy@droprule}}\ignorespaces{\hbox{\kern 32.41667pt\raise 0.0pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\lx@xy@tip{1}\lx@xy@tip{-1}}}}}}{\hbox{\lx@xy@droprule}}{\hbox{\lx@xy@droprule}}\ignorespaces\ignorespaces\ignorespaces\ignorespaces{}{\hbox{\lx@xy@droprule}}\ignorespaces\ignorespaces\ignorespaces{\hbox{\kern-16.2397pt\raise-15.66666pt\hbox{{}\hbox{\kern 0.0pt\raise 0.0pt\hbox{\hbox{\kern 3.0pt\hbox{\hbox{\kern 0.0pt\raise-1.75pt\hbox{\(\scriptstyle{f_{Z}}\)}}}\kern 3.0pt}}}}}}\ignorespaces{\hbox{\kern 0.0pt\raise-24.0pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\lx@xy@tip{1}\lx@xy@tip{-1}}}}}}{\hbox{\lx@xy@droprule}}{\hbox{\lx@xy@droprule}}{\hbox{\kern 32.41667pt\raise 0.0pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\hbox{\kern 3.0pt\raise-2.5pt\hbox{\(\textstyle{\mathfrak{Y}\ignorespaces\ignorespaces\ignorespaces\ignorespaces}\)}}}}}}}\ignorespaces\ignorespaces\ignorespaces\ignorespaces{}{\hbox{\lx@xy@droprule}}\ignorespaces\ignorespaces\ignorespaces{\hbox{\kern 39.16667pt\raise-15.66666pt\hbox{{}\hbox{\kern 0.0pt\raise 0.0pt\hbox{\hbox{\kern 3.0pt\hbox{\hbox{\kern 0.0pt\raise-2.43056pt\hbox{\(\scriptstyle{\mathfrak{f}}\)}}}\kern 3.0pt}}}}}}\ignorespaces{\hbox{\kern 39.16667pt\raise-24.0pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\lx@xy@tip{1}\lx@xy@tip{-1}}}}}}{\hbox{\lx@xy@droprule}}{\hbox{\lx@xy@droprule}}{\hbox{\kern-6.77083pt\raise-31.33331pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\hbox{\kern 3.0pt\raise-2.5pt\hbox{\(\textstyle{Z\ignorespaces\ignorespaces\ignorespaces\ignorespaces}\)}}}}}}}\ignorespaces\ignorespaces\ignorespaces\ignorespaces{\hbox{\kern 6.77084pt\raise-31.33331pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\lx@xy@tip{1}\lx@xy@tip{-1}}}}}}{\hbox{\lx@xy@droprule}}\ignorespaces{\hbox{\kern 32.41667pt\raise-31.33331pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\lx@xy@tip{1}\lx@xy@tip{-1}}}}}}{\hbox{\lx@xy@droprule}}{\hbox{\lx@xy@droprule}}{\hbox{\kern 32.41667pt\raise-31.33331pt\hbox{\hbox{\kern 0.0pt\raise 0.0pt\hbox{\hbox{\kern 3.0pt\raise-2.5pt\hbox{\(\textstyle{\mathfrak{X}}\)}}}}}}}\ignorespaces}}}}\ignorespaces\end{gathered}$$

which is a special case of the diagram (2).

Let $\mathscr{G}$ be a flat pro-quasi-coherent pro-sheaf on $\mathfrak{Y}$. Then, with the notation of the pullback diagram (4), the rule $(\mathfrak{f}_{*}\mathscr{G})^{(Z)}=(f_{Z})_{*}(\mathscr{G}^{(W)})$ defines a flat pro-quasi-coherent pro-sheaf $\mathfrak{f}_{*}\mathscr{G}$ on $\mathfrak{X}$. One needs to use the affine base change lemma for quasi-coherent sheaves [21, Lemma Tag 02KG], [33, Lemma 3.3(a)] in order to construct the isomorphisms (ii) from Section 3.1 above for the flat quasi-coherent sheaves $(\mathfrak{f}_{*}\mathscr{G})^{(Z)}$ defined in this way.

The resulting functor

$$\mathfrak{f}_{*}\colon\mathfrak{Y}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}\mskip 1.5mu\relbar\joinrel\relbar\joinrel\rightarrow\mskip 1.5mu\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$$

is called the functor of *direct image* of flat pro-quasi-coherent pro-sheaves. For any flat affine morphism of ind-schemes $\mathfrak{f}$, the direct image functor $\mathfrak{f}_{*}$  (5) is exact (as a functor of exact categories).

For any flat affine morphism of ind-schemes $\mathfrak{f}$, the direct image functor $\mathfrak{f}_{*}$  (5) is right adjoint to the inverse image functor $\mathfrak{f}^{*}$  (3)  [33, Sections 3.3 and 3.4].

### 3.3. Very flat modules and ring homomorphisms

The concept of very flatness was introduced in the present author’s preprint on contraherent cosheaves [29, Sections 1.1, 1.10, and 4.1]. Further significant developments in this context are the papers [49], [43], and [16]. For discussions of the complementary concept of contraadjustedness, see [29, Sections 1.1, 2.5, and 4.1] and the papers [49, 30, 34]. Another reference source is the preprint [38].

All rings and modules in this paper are associative and unital. Given an associative ring $R$, we denote by $R{\operatorname{\mathsf{--Mod}}}$ the abelian category of left $R$-modules. The full subcategory of flat left $R$-modules is denoted by $R{\operatorname{\mathsf{--Mod}}}_{\mathsf{fl}}\subset R{\operatorname{\mathsf{--Mod}}}$.

A left $R$-module $C$ is called *cotorsion* (in the sense of Enochs [12]) if $\Ext^{1}_{R}(F,C)=0$ for all flat left $R$-modules $C$, or equivalently, $\Ext^{n}_{R}(F,C)=0$ for all flat left $R$-modules $C$ and all $n\geq 1$. The class of cotorsion $R$-modules is closed under extensions, cokernels of injective morphisms, and infinite direct products in $R{\operatorname{\mathsf{--Mod}}}$. We denote the full subcategory of cotorsion left $R$-modules by $R{\operatorname{\mathsf{--Mod}}}^{\mathsf{cot}}\subset R{\operatorname{\mathsf{--Mod}}}$. The full subcategories $R{\operatorname{\mathsf{--Mod}}}_{\mathsf{fl}}$ and $R{\operatorname{\mathsf{--Mod}}}^{\mathsf{cot}}$ inherit exact category structures from the abelian exact structure of $R{\operatorname{\mathsf{--Mod}}}$.

Let $R$ be a commutative ring. Given an element $s\in R$, we denote by $R[s^{-1}]$ the ring obtained from $R$ by formally inverting the element $s$. In other words, $R[s^{-1}]$ is the ring of regular functions on the principal affine open subscheme in $\Spec R$ corresponding to $s$, or the localization of $R$ at the multiplicative subset $\{1,s,s^{2},s^{3},\dotsc\}$. The $R$-module $R[s^{-1}]$ is flat of projective dimension at most $1$  [30, proof of Lemma 2.1], [38, Remark 5.1].

An $R$-module $C$ is said to be *contraadjusted* if $\Ext^{1}_{R}(R[s^{-1}],C)=0$ for all $s\in R$. The class of contraadjusted $R$-modules is closed under extensions and infinite direct products in $R{\operatorname{\mathsf{--Mod}}}$. Any quotient $R$-module of a contraadjusted $R$-module is contraadjusted. All cotorsion $R$-modules are contraadjusted. We denote the full subcategory of contraadjusted $R$-modules by $R{\operatorname{\mathsf{--Mod}}}^{\mathsf{cta}}\subset R{\operatorname{\mathsf{--Mod}}}$.

An $R$-module $F$ is said to be *very flat* if $\Ext^{1}_{R}(F,C)=0$ for all contraadjusted $R$-modules $C$. The class of very flat $R$-modules is closed under extensions, kernels of surjective morphisms, and infinite direct sums in $R{\operatorname{\mathsf{--Mod}}}$. All very flat $R$-modules have projective dimensions at most $1$  [29, Section 1.1]. All very flat $R$-modules are flat. We denote the full subcategory of very flat $R$-modules by $R{\operatorname{\mathsf{--Mod}}}_{\mathsf{vfl}}\subset R{\operatorname{\mathsf{--Mod}}}_{\mathsf{fl}}\subset R{\operatorname{\mathsf{--Mod}}}$. The full subcategories $R{\operatorname{\mathsf{--Mod}}}^{\mathsf{cta}}$ and $R{\operatorname{\mathsf{--Mod}}}_{\mathsf{vfl}}$ inherit exact category structures from the abelian exact structure of $R{\operatorname{\mathsf{--Mod}}}$.

The following characterization of very flat $R$-modules [29, Corollary 1.1.4], based on the results of the paper [11], may be more intuitive than the abstract homological algebra definition above. An $R$-module $G$ is very flat if and only if it is a direct summand of an $R$-module $F$ admitting an increasing filtration $(F_{i}\subset F)_{i\in\alpha}$, indexed by some ordinal $\alpha$, with the successive quotient $R$-modules $F_{i+1}/F_{i}$ of the form $F_{i+1}/F_{i}\simeq R[s_{i}^{-1}]$ for some elements $s_{i}\in R$,  $0\leq i<\alpha$. Here the notation presumes that the filtration is given by a smooth chain of $R$-submodules with $F_{0}=0$, $F_{i}\subset F_{j}$ for all $0\leq i\leq j\leq\alpha$, $F_{j}=\bigcup_{i<j}F_{i}$ for all limit ordinals $j\leq\alpha$, and $F_{\alpha}=F$.

For any affine scheme $U$ with an affine open subscheme $V\subset U$, the ring $\mathcal{O}(V)$ is very flat as an $\mathcal{O}(U)$-module [29, Lemma 1.2.4]. Much more generally, for any homomorphism of commutative rings $R\longrightarrow S$ such that $S$ is a finitely presented $R$-algebra and a flat $R$-module, the $R$-module $S$ is actually very flat [43, Main Theorem 1.1].

A homomorphism of commutative rings $R\longrightarrow S$ is said to be *very flat* if, for every element $s\in S$, the ring $S[s^{-1}]$ is very flat as an $R$-module [43, Section 9], [38, Section 6.1]. If this is the case, the ring $S$ is also said to be a *very flat commutative $R$-algebra*. This condition first appears in [29, Lemma 1.2.3]. Requiring very flatness of the $R$-module $S$ itself is *not* sufficient here [43, Example 9.7], [38, Section 6.1].

### 3.4. Very flat sheaves and morphisms of schemes

A quasi-coherent sheaf $\mathcal{F}$ on a scheme $X$ is said to be *very flat* if, for every affine open subscheme $U\subset X$, the $\mathcal{O}_{X}(U)$-module $\mathcal{F}(U)$ is very flat. It suffices to check this condition for affine open subschemes $U$ belonging to any chosen affine open covering of the scheme $X$  [29, Lemma 1.2.6(a) and Section 1.10], [34, Example 2.5].

We denote the full subcategory of very flat quasi-coherent sheaves by $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{vfl}}\subset X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}\subset X{\operatorname{\mathsf{--Qcoh}}}$. The full subcategory $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{vfl}}$ is closed under extensions, kernels of epimorphisms, and infinite coproducts in the abelian category $X{\operatorname{\mathsf{--Qcoh}}}$ (and in its full subcategory $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$); so $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ inherits an exact category structure from the abelian exact structure of $X{\operatorname{\mathsf{--Qcoh}}}$.

For any morphism of schemes $f\colon Y\longrightarrow X$, the inverse image functor $f^{*}\colon X{\operatorname{\mathsf{--Qcoh}}}\allowbreak\longrightarrow Y{\operatorname{\mathsf{--Qcoh}}}$ takes very flat quasi-coherent sheaves on $X$ to very flat quasi-coherent sheaves on $Y$  [29, Lemma 1.2.2(b) and Section 1.10].

A morphism of schemes $f\colon Y\longrightarrow X$ is said to be *very flat* if, for every pair of affine open subschemes $V\subset Y$ and $U\subset X$ such that $f(V)\subset U$, the $\mathcal{O}_{X}(U)$-algebra $\mathcal{O}_{Y}(V)$ is very flat. Requiring this for all pairs of affine open subschemes $V\subset Y$ and $U\subset X$ as above is equivalent to requiring the $\mathcal{O}_{X}(U)$-module $\mathcal{O}_{Y}(V)$ to be very flat for all such pairs of affine open subschemes.

Let $X=\bigcup_{\alpha}U_{\alpha}$ be an open covering of $X$. Then a morphism of schemes $f\colon Y\longrightarrow X$ is very flat if and only if, for every index $\alpha$ and every affine open subscheme $V\subset Y$ such that $f(V)\subset U_{\alpha}$, the $\mathcal{O}_{X}(U_{\alpha})$-module $\mathcal{O}_{Y}(V)$ is very flat [29, Corollary 1.2.5(b), Lemma 1.2.6(a), and Section 1.10].

Let $X=\bigcup_{\alpha}U_{\alpha}$ and $Y=\bigcup_{\alpha}V_{\alpha}$ be affine open coverings of the schemes $X$ and $Y$, indexed by the same set of indices $\alpha$, such that one has $f(V_{\alpha})\subset U_{\alpha}$ for every $\alpha$. Then the morphism of schemes $f$ is very flat if and only if, for every index $\alpha$, the $\mathcal{O}_{X}(U_{\alpha})$-algebra $\mathcal{O}_{Y}(V_{\alpha})$ is very flat [29, Lemma 1.8.6 and Section 1.10].

For any very flat affine morphism of schemes $f\colon Y\longrightarrow X$, the direct image functor $f_{*}\colon Y{\operatorname{\mathsf{--Qcoh}}}\longrightarrow X{\operatorname{\mathsf{--Qcoh}}}$ takes very flat quasi-coherent sheaves on $Y$ to very flat quasi-coherent sheaves on $X$  [29, Lemma 1.2.3(b) and Section 1.10].

### 3.5. Very flat pro-quasi-coherent pro-sheaves

Let $\mathfrak{X}$ be an ind-scheme. A flat pro-quasi-coherent pro-sheaf $\mathscr{F}$ on $\mathfrak{X}$ is said to be *very flat* if, for every closed subscheme $Z\subset\mathfrak{X}$, the flat quasi-coherent sheaf $\mathscr{F}^{(Z)}$ on $Z$ is very flat.

Given a representation of $\mathfrak{X}$ by a directed diagram of closed immersions of concentrated schemes $(X_{\gamma})_{\gamma\in\Gamma}$, it suffices to check the very flatness condition above for the closed subschemes $Z=X_{\gamma}\subset\mathfrak{X}$,  $\gamma\in\Gamma$. This follows from the stability of the class of very flat quasi-coherent sheaves under inverse images with respect to morphisms of schemes.

We denote the full subcategory of very flat pro-quasi-coherent pro-sheaves by $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{vfl}}\subset\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$. The full subcategory of very flat pro-quasi-coherent pro-sheaves $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{vfl}}$ is closed under extensions, kernels of admissible epimorphisms, and infinite coproducts in the exact category of flat pro-quasi-coherent pro-sheaves $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$; so the full subcategory $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{vfl}}$ inherits an exact category structure from $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$.

For any morphism of ind-schemes $\mathfrak{f}\colon\mathfrak{Y}\longrightarrow\mathfrak{X}$, the inverse image functor $\mathfrak{f}^{*}$  (3) takes very flat pro-quasi-coherent pro-sheaves on $\mathfrak{X}$ to very flat pro-quasi-coherent pro-sheaves on $\mathfrak{Y}$. So we have an exact inverse image functor

$$\mathfrak{f}^{*}\colon\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{vfl}}\mskip 1.5mu\relbar\joinrel\relbar\joinrel\rightarrow\mskip 1.5mu\mathfrak{Y}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{vfl}}.$$

Our next aim is to define the notion of a very flat morphism of ind-schemes. The property of a morphism of schemes to be very flat is *not* known to be stable under pullbacks; so the theory of Section 2.4 is not applicable. However, the very flatness of morphisms of schemes is preserved by the pullbacks with respect to locally closed immersions of schemes [29, Lemma 2.10.1].

Let $\mathfrak{f}:\mathfrak{Y}\longrightarrow\mathfrak{X}$ be a morphism of ind-schemes that is “representable by (concentrated) schemes”. So, for every closed subscheme $Z\subset\mathfrak{X}$, the ind-scheme $W=Z\times_{\mathfrak{X}}\mathfrak{Y}$ is a concentrated scheme (and a closed subscheme in $\mathfrak{Y}$). We will say that the morphism of ind-schemes $\mathfrak{f}$ is *very flat* if, for every closed subscheme $Z\subset\mathfrak{X}$, the morphism of schemes $W=Z\times_{\mathfrak{X}}\mathfrak{Y}\longrightarrow Z$ is very flat.

Once again, given a representation of $\mathfrak{X}$ by a directed diagram of closed immersions of concentrated schemes $(X_{\gamma})_{\gamma\in\Gamma}$, it suffices to check the very flatness condition above for the closed subschemes $Z=X_{\gamma}\subset\mathfrak{X}$,  $\gamma\in\Gamma$. This follows from the stability of the class of very flat morphisms of schemes under the pullbacks by closed immersions.

In particular, all open immersions of ind-schemes are very flat morphisms (since all open immersions of schemes are very flat morphisms).

For any very flat affine morphism of ind-schemes $\mathfrak{f}\colon\mathfrak{Y}\longrightarrow\mathfrak{X}$, the direct image functor $\mathfrak{f}_{*}$  (5) takes very flat pro-quasi-coherent pro-sheaves on $\mathfrak{Y}$ to very flat pro-quasi-coherent pro-sheaves on $\mathfrak{X}$. So we have an exact direct image functor

$$\mathfrak{f}_{*}\colon\mathfrak{Y}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{vfl}}\mskip 1.5mu\relbar\joinrel\relbar\joinrel\rightarrow\mskip 1.5mu\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{vfl}}.$$

###### Example 3.2.

We continue the discussion of ind-affine $\aleph_{0}$-ind-schemes started in Lemma 2.7 and Example 3.1, and keep the notation introduced there.

Let $\mathfrak{R}$ be a complete, separated topological commutative ring with a countable base of neighborhoods of zero consisting of open ideals. Then an $\mathfrak{R}$-contramodule $\mathfrak{F}$ is said to be *very flat* if, for every open ideal $\mathfrak{I}\subset\mathfrak{R}$, the $\mathfrak{R}/\mathfrak{I}$-module $\mathfrak{R}/\mathfrak{I}\odot_{\mathfrak{R}}\mathfrak{F}\simeq\mathfrak{F}(\mathfrak{I}\rightthreetimes\mathfrak{F})$ is very flat [29, Section E.4], [42, Example 7.12(3)] (cf. [41, Section 2.12] for a special case). It suffices to check this condition for open ideals $\mathfrak{I}$ belonging to any chosen base of neighborhoods of zero in $\mathfrak{R}$ consisting of open ideals.

All very flat contramodules are flat (since all very flat modules over commutative rings are flat). The full subcategory of very flat $\mathfrak{R}$-contramodules $\mathfrak{R}{\operatorname{\mathsf{--Contra}}}_{\mathsf{vfl}}$ is closed under extensions and kernels of epimorphisms in $\mathfrak{R}{\operatorname{\mathsf{--Contra}}}$ (or, which is the same, closed under extensions and kernels of admissible epimorphisms in $\mathfrak{R}{\operatorname{\mathsf{--Contra}}}_{\mathsf{fl}}$), so it inherits an exact category structure.

Let $\mathfrak{U}=\Spf\mathfrak{R}$ be the strict ind-affine $\aleph_{0}$-ind-scheme corresponding to $\mathfrak{R}$. Then the equivalence of exact categories from Example 3.1 restricts to an equivalence of exact subcategories

$$\mathfrak{U}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{vfl}}\simeq\mathfrak{R}{\operatorname{\mathsf{--Contra}}}_{\mathsf{vfl}}.$$

## 4. Accessibility and Pseudolimits

### 4.1. Background on accessible categories

Let $\kappa$ be a regular cardinal. We refer to the book [1, Theorem 1.5, Definition 1.13, and Remark 1.21] and the paper [2] for a discussion of the definitions of, the difference between, and the essential equivalence of the *$\kappa$-directed* and *$\kappa$-filtered* colimits in categories. Let us only mention, to avoid any confusion, that a poset $\Gamma$ is said to be $\kappa$-directed if any subposet of cardinality smaller than $\kappa$ has an upper bound in $\Gamma$.

Let $\mathsf{K}$ be a category with $\kappa$-directed colimits. An object $K\in\mathsf{K}$ is said to be *$\kappa$-presentable* if the functor $\Mor_{\mathsf{K}}(K,{-})\colon\mathsf{K}\longrightarrow\mathsf{Sets}$ preserves $\kappa$-directed (or equivalently, $\kappa$-filtered) colimits.

The category $\mathsf{K}$ is said to be *$\kappa$-accessible* if there exists a *set* (rather than a proper class) of objects $\mathsf{S}\subset\mathsf{K}$ such that all the objects of $\mathsf{S}$ are $\kappa$-presentable in $\mathsf{K}$ and every object of $\mathsf{K}$ is a $\kappa$-directed colimit of objects from $\mathsf{S}$  [1, Definition 2.1]. If this is the case, then the $\kappa$-presentable objects of $\mathsf{K}$ are precisely all the retracts of the objects from $\mathsf{S}$.

A category is said to be *accessible* if it is $\kappa$-accessible for some regular cardinal $\kappa$  [1, Remark 2.2(1)]. The $\aleph_{0}$-accessible categories are called *finitely accessible*, and the $\aleph_{1}$-accessible categories can be similarly called *countably accessible*. The same terminology applies to objects: the $\aleph_{0}$-presentable objects are called *finitely presentable*, and the $\aleph_{1}$-presentable objects are likewise called *countably presentable*.

In a $\kappa$-accessible category $\mathsf{K}$, every object $K\in\mathsf{K}$ has a presentability rank [1, [Remark 2.2(3)]. This means that for every $K\in\mathsf{K}$ there exists a regular cardinal $\rho\geq\kappa$ such that the object $K$ is $\rho$-presentable.

A $\kappa$-accessible category where all colimits exist is said to be *locally $\kappa$-presentable* [1, Definition 1.17 and Theorem 1.20]. A category is said to be *locally presentable* if it is locally $\kappa$-presentable for some regular cardinal $\kappa$. The locally $\aleph_{0}$-presentable categories are called *locally finitely presentable* [1, Definition 1.9 and Theorem 1.11].

### 4.2. Background of pseudolimits

Accessibility of pseudolimits of accessible categories is a result from the book [24, Theorem 5.1.6]. More precise bounds on the accessibility ranks of the pseudolimits are provided by results of the unpublished old preprint [54, Theorem 3.8, Corollary 3.9, and Remark 3.11(II)], rediscovered in the recent paper [36]. An introductory discussion can be found in [1, Section 2.H].

In this section we do not discuss any weighted pseudolimits/bilimits generally, but rather concentrate on the concrete constructions of the products, *inserters*, and *equifiers*, as well as the *pseudopullbacks* and what we call the *isomorphers* (otherwise known as *iso-inserters*) of categories.

###### Proposition 4.1.

Let $\kappa$ be a regular cardinal, $\Xi$ be a set of cardinality smaller than $\kappa$, and $(\mathsf{K}_{\xi})_{\xi\in\Xi}$ be a $\Xi$-indexed family of $\kappa$-accessible categories. Then the Cartesian product category $\mathsf{K}=\prod_{\xi\in\Xi}\mathsf{K}_{\xi}$ is $\kappa$-accessible. The $\kappa$-presentable objects of $\mathsf{K}$ are precisely all the families of objects $(S_{\xi}\in\mathsf{K}_{\xi})_{\xi\in\Xi}$ such that the object $S_{\xi}$ is $\kappa$-presentable in $\mathsf{K}_{\xi}$ for every index $\xi\in\Xi$.

###### Proof.

This is a corrected version of [1, Proposition 2.67], as per [36, Proposition 2.1]. ∎

Let $\lambda$ be an ordinal and $\mathsf{K}$ be a category. A *$\lambda$-indexed chain* (of objects and morphisms) in $\mathsf{K}$ is a functor $\lambda\longrightarrow\mathsf{K}$. Here we are using the observations that any ordinal can be viewed as a poset, and any poset $\Gamma$ can be viewed as a category with a morphism $\gamma^{\prime}\longrightarrow\gamma^{\prime\prime}$ for every pair of elements $\gamma^{\prime}\leq\gamma^{\prime\prime}\in\Gamma$; so an ordinal $\lambda$ can be viewed as a category. In particular, this applies to any cardinal $\lambda$.

Let $\mathsf{K}$ and $\mathsf{L}$ be two categories, and let $F$, $G\colon\mathsf{K}\rightrightarrows\mathsf{L}$ be two functors from $\mathsf{K}$ to $\mathsf{L}$. In this context, the *inserter category* $\mathsf{D}$ is defined as the category of pairs $(K,\theta)$, where $K\in\mathsf{K}$ is an object and $\theta\colon F(K)\longrightarrow G(K)$ is a morphism in $\mathsf{L}$. Morphisms in $\mathsf{D}$ are defined in the obvious way.

###### Proposition 4.2.

Let $\kappa$ be a regular cardinal and $\lambda$ be an infinite cardinal smaller than $\kappa$. Let $\mathsf{K}$ and $\mathsf{L}$ be two $\kappa$-accessible categories where colimits of all $\lambda$-indexed chains exist. Let $F$, $G\colon\mathsf{K}\rightrightarrows\mathsf{L}$ be a parallel pair of functors preserving $\kappa$-directed colimits and colimits of $\lambda$-indexed chains, and taking $\kappa$-presentable objects to $\kappa$-presentable objects. Then the inserter category $\mathsf{D}$ is $\kappa$-accessible. An object $(K,\theta)\in\mathsf{D}$ is $\kappa$-presentable if and only if the object $K$ is $\kappa$-presentable in $\mathsf{K}$.

###### Proof.

This is [54, Theorem 3.8, Corollary 3.9, and Remark 3.11(II)] or [36, Theorem 4.1]. ∎

Let $\mathsf{D}$ and $\mathsf{M}$ be two categories, let $F$, $G\colon\mathsf{D}\rightrightarrows\mathsf{M}$ be two functors, and let $\phi$, $\psi\colon F\rightrightarrows G$ be two natural transformations. In this context, the *equifier category* $\mathsf{E}$ is the full subcategory $\mathsf{E}\subset\mathsf{D}$ consisting of all the objects $D\in\mathsf{D}$ for which the two morphisms $\phi_{D}$ and $\psi_{D}\colon F(D)\rightrightarrows G(D)$ are equal to each other.

###### Proposition 4.3.

Let $\kappa$ be a regular cardinal and $\lambda$ be an infinite cardinal smaller than $\kappa$. Let $\mathsf{D}$ and $\mathsf{M}$ be two $\kappa$-accessible categories where colimits of all $\lambda$-indexed chains exist. Let $F$, $G\colon\mathsf{D}\rightrightarrows\mathsf{M}$ be a parallel pair of functors preserving $\kappa$-directed colimits and colimits of $\lambda$-indexed chains, and taking $\kappa$-presentable objects to $\kappa$-presentable objects. Let $\phi$, $\psi\colon F\rightrightarrows G$ be two natural transformations. Then the equifier category $\mathsf{E}$ is $\kappa$-accessible. An object of $\mathsf{E}$ is $\kappa$-presentable if and only if it is $\kappa$-presentable in $\mathsf{D}$.

###### Proof.

This is [54, Theorem 3.8, Corollary 3.9, and Remark 3.11(II)] or [36, Theorem 3.1]. ∎

Let $\mathsf{K}$, $\mathsf{L}$, and $\mathsf{M}$ be three categories, and let $F\colon\mathsf{K}\longrightarrow\mathsf{M}$ and $G\colon\mathsf{L}\longrightarrow\mathsf{M}$ be two functors. In this context, the *pseudopullback category* $\mathsf{P}$ is defined as the category of triples $(K,L,\theta)$, where $K\in\mathsf{K}$ and $L\in\mathsf{L}$ are two objects and $\theta\colon F(K)\simeq G(L)$ is an isomorpsm in $\mathsf{M}$. Morphisms in $\mathsf{P}$ are defined in the obvious way.

###### Corollary 4.4.

Let $\kappa$ be a regular cardinal and $\lambda$ be an infinite cardinal smaller than $\kappa$. Let $\mathsf{K}$, $\mathsf{L}$, and $\mathsf{M}$ be three $\kappa$-accessible categories where colimits of all $\lambda$-indexed chains exist. Let $F\colon\mathsf{K}\longrightarrow\mathsf{M}$ and $G\colon\mathsf{L}\longrightarrow\mathsf{M}$ be two functors preserving $\kappa$-directed colimits and colimits of $\lambda$-indexed chains, and taking $\kappa$-presentable objects to $\kappa$-presentable objects. Then the pseupopullback category $\mathsf{P}$ is $\kappa$-accessible. An object $(K,L,\theta)\in\mathsf{P}$ is $\kappa$-presentable if and only if the object $K$ is $\kappa$-presentable in $\mathsf{K}$ and the object $L$ is $\kappa$-presentable in $\mathsf{L}$.

###### Proof.

This is [54, Remark 3.2(I), Theorem 3.8, Corollary 3.9, and Remark 3.11(II)], or [52, Pseudopullback Theorem 2.2] (based on [8, Proposition 3.1]), or [36, Corollary 5.1]. This corollary can be easily deduced from Propositions 4.1, 4.2, and 4.3. ∎

Let $\mathsf{K}$ and $\mathsf{L}$ be two categories, and let $F$, $G\colon\mathsf{K}\rightrightarrows\mathsf{L}$ be two functors from $\mathsf{K}$ to $\mathsf{L}$. In this context, the *isomorpher* (or *iso-inserter*) *category* $\mathsf{D}$ is defined as the category of pairs $(K,\theta)$, where $K\in\mathsf{K}$ is an object and $\theta\colon F(K)\simeq G(K)$ is an isomorphism in $\mathsf{L}$. Morphisms in $\mathsf{D}$ are defined in the obvious way.

###### Corollary 4.5.

Let $\kappa$ be a regular cardinal and $\lambda$ be an infinite cardinal smaller than $\kappa$. Let $\mathsf{K}$ and $\mathsf{L}$ be two $\kappa$-accessible categories where colimits of all $\lambda$-indexed chains exist. Let $F$, $G\colon\mathsf{K}\rightrightarrows\mathsf{L}$ be a parallel pair of functors preserving $\kappa$-directed colimits and colimits of $\lambda$-indexed chains, and taking $\kappa$-presentable objects to $\kappa$-presentable objects. Then the isomorpher category $\mathsf{D}$ is $\kappa$-accessible. An object $(K,\theta)\in\mathsf{D}$ is $\kappa$-presentable if and only if the object $K$ is $\kappa$-presentable in $\mathsf{K}$.

###### Proof.

This is [54, Remark 3.2(I), Theorem 3.8, Corollary 3.9, and Remark 3.11(II)] or [36, Remark 5.2]. This corollary is essentially an equivalent restatement of the previous one. ∎

Given an additive category $\mathsf{K}$, we denote by $\mathsf{Com}(\mathsf{K})$ the additive category of (unbounded) complexes in $\mathsf{K}$. An additive category is said to be *$\kappa$-accessible* if it is $\kappa$-accessible as an abstract category.

###### Proposition 4.6.

Let $\kappa$ be a regular cardinal and $\lambda$ be an infinite cardinal smaller than $\kappa$. Let $\mathsf{K}$ be a $\kappa$-accessible additive category where colimits of all $\lambda$-indexed chains exist. Then the additive category $\mathsf{Com}(\mathsf{K})$ of complexes in $\mathsf{K}$ is $\kappa$-accessible. A complex $K^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ in $\mathsf{K}$ is $\kappa$-presentable as an object of $\mathsf{Com}(\mathsf{K})$ if and only if all its terms $K^{n}$,  $n\in\mathbb{Z}$, are $\kappa$-presentable in $\mathsf{K}$.

###### Proof.

This is a special case of [36, Theorem 6.2]; cf. [36, proof of Corollary 10.4]. ∎

###### Lemma 4.7.

Let $\kappa$ be a regular cardinal and $\mathsf{K}$ be a locally $\kappa$-presentable additive category. Then the additive category $\mathsf{Com}(\mathsf{K})$ of complexes in $\mathsf{K}$ is locally $\kappa$-presentable. In the case of an uncountable regular cardinal $\kappa\geq\aleph_{1}$, a complex $K^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ in $\mathsf{K}$ is $\kappa$-presentable as an object of $\mathsf{Com}(\mathsf{K})$ if and only if all its terms $K^{n}$,  $n\in\mathbb{Z}$, are $\kappa$-presentable in $\mathsf{K}$. In the case of the countable cardinal $\kappa=\aleph_{0}$, a complex $K^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ in $\mathsf{K}$ is finitely presentable as an object of $\mathsf{Com}(\mathsf{K})$ if and only if $K^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ *is bounded and* all its terms $K^{n}$,  $n\in\mathbb{Z}$, are finitely presentable in $\mathsf{K}$.

###### Proof.

The case of $\kappa\geq\aleph_{1}$ is covered by Proposition 4.6 (take $\lambda=\aleph_{0}$). In the case of $\kappa=\aleph_{0}$, the first assertion of the lemma is covered by [45, Lemma 6.3], and the second assertion can be discerned from the same argument using [50, Lemma A.3(2)]. Another relevant reference is [20, Theorem 1.2]. ∎

### 4.3. Background on accessibility over schemes

Let $R$ be an associative ring. Then the abelian category $R{\operatorname{\mathsf{--Mod}}}$ is locally finitely presentable, hence also locally $\kappa$-presentable for all regular cardinals $\kappa$. An $R$-module is $\kappa$-presentable if and only if it is (isomorphic to) the cokernel of a morphism of two free $R$-modules with fewer than $\kappa$ generators.

Let $X$ be a scheme. A quasi-coherent sheaf $\mathcal{M}$ on $X$ is said to be *locally $\kappa$-presentable* if, for every affine open subscheme $U\subset X$, the $\mathcal{O}_{X}(U)$-module $\mathcal{M}(U)$ is $\kappa$-presentable. It suffices to check this condition for affine open subschemes $U$ belonging to any chosen affine open covering of the scheme $X$  [46, Lemma 3.1].

For any morphism of schemes $f\colon Y\longrightarrow X$, the inverse image functor $f^{*}\colon X{\operatorname{\mathsf{--Qcoh}}}\allowbreak\longrightarrow Y{\operatorname{\mathsf{--Qcoh}}}$ takes locally $\kappa$-presentable quasi-coherent sheaves on $X$ to locally $\kappa$-presentable quasi-coherent sheaves on $Y$.

Let $X$ be a concentrated scheme. Then the abelian category $X{\operatorname{\mathsf{--Qcoh}}}$ is locally finitely presentable [18, 0.5.2.5 and Corollaire I.6.9.12], [21, Definition Tag 01BN and Lemma Tag 01PJ or 01PK], hence also locally $\kappa$-presentable for all regular cardinals $\kappa$. An quasi-coherent sheaf on $X$ is $\kappa$-presentable if and only if it is locally $\kappa$-presentable in the sense of the previous paragraph (see also [46, Remark 4.6]).

###### Proposition 4.8.

Let $X$ be a concentrated scheme and $\kappa\geq\aleph_{1}$ be an uncountable regular cardinal. Then the category $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ of flat quasi-coherent sheaves on $X$ is $\kappa$-accessible. A flat quasi-coherent sheaf on $X$ is $\kappa$-presentable as an object of $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ if and only if it is locally $\kappa$-presentable (or equivalently, $\kappa$-presentable as an object of $X{\operatorname{\mathsf{--Qcoh}}}$).

###### Proof.

This is essentially [46, Theorem 3.5] (see also [46, Theorem 4.5]). ∎

For an exact category $\mathsf{E}$, we denote by $\mathsf{Ac}(\mathsf{E})\subset\mathsf{Com}(\mathsf{E})$ the full subcategory of acyclic complexes in $\mathsf{E}$. In particular, the notation $\mathsf{Ac}(X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})$ stands for the category of all acyclic complexes in the exact category $X{\operatorname{\mathsf{--Qcoh}}}$ of flat quasi-coherent sheaves on $X$. Notice that a complex in $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ that is acyclic in $X{\operatorname{\mathsf{--Qcoh}}}$ *need not* be acyclic in $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$, that is $\mathsf{Ac}(X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})\neq\mathsf{Com}(X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})\cap\mathsf{Ac}({\operatorname{\mathsf{--Qcoh}}})$. The complexes acyclic in $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ are otherwise known as *pure acyclic complexes* of flat quasi-coherent sheaves.

###### Proposition 4.9.

Let $X$ be a concentrated scheme and $\kappa\geq\aleph_{1}$ be an uncountable regular cardinal. Then the category $\mathsf{Com}(X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})$ of complexes of flat quasi-coherent sheaves on $X$ is $\kappa$-accessible. A complex $\mathcal{F}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ of flat quasi-coherent sheaves on $X$ is $\kappa$-presentable as an object of $\mathsf{Com}(X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})$ if and only if all its terms $\mathcal{F}^{n}$,  $n\in\mathbb{Z}$, are locally $\kappa$-presentable quasi-coherent sheaves.

###### Proof.

This is essentially [46, Theorem 5.1]. Alternatively, the assertion is provable by comparing Propositions 4.6 and 4.8. ∎

###### Proposition 4.10.

Let $X$ be a concentrated scheme and $\kappa\geq\aleph_{1}$ be an uncountable regular cardinal. Then the category $\mathsf{Ac}(X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})$ of pure acyclic complexes of flat quasi-coherent sheaves on $X$ is $\kappa$-accessible. A pure acyclic complex $\mathcal{F}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ of flat quasi-coherent sheaves on $X$ is $\kappa$-presentable as an object of $\mathsf{Ac}(X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})$ if and only if all its terms $\mathcal{F}^{n}$,  $n\in\mathbb{Z}$, are locally $\kappa$-presentable quasi-coherent sheaves.

###### Proof.

This is essentially [46, Theorem 5.2]. ∎

### 4.4. Accessibility of flat pro-quasi-coherent pro-sheaves

Let $\mu$ be an infinite cardinal. An (ind-concentrated) ind-scheme $\mathfrak{X}$ is said to be an *$\mu$-ind-scheme* if $\mathfrak{X}$ can be represented by a directed diagram of concentrated schemes $(X_{\gamma})_{\gamma\in\Gamma}$ indexed by a poset $\Gamma$ of cardinality smaller than or equal to $\mu$.

The obvious version of Lemma 2.4 is valid for directed (sub)posets of cardinality $\leq\mu$ in place of countable directed (sub)posets. The proof is the same, based on the fact that for any directed poset $\Lambda$ and any subset $\Lambda^{\prime\prime}\subset\Lambda$ of cardinality $\leq\mu$ there is a directed subposet $\Lambda^{\prime}\subset\Lambda$ of cardinality $\leq\mu$ such that for every $\lambda^{\prime\prime}\in\Lambda^{\prime\prime}$ there exists $\lambda^{\prime}\in\Lambda^{\prime}$ with $\lambda^{\prime\prime}\leq\lambda^{\prime}$ in $\Lambda$. In this sense, the notion of a strict $\mu$-ind-scheme is well-behaved.

The following theorem is the main result of Section 4.

###### Theorem 4.11.

Let $\mu$ be an infinite cardinal, $\kappa\geq\aleph_{1}$, $\kappa>\mu$ be a regular cardinal, and $\mathfrak{X}$ be an (ind-concentrated) $\mu$-ind-scheme. Then the category $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ of flat pro-quasi-coherent pro-sheaves on $\mathfrak{X}$ is $\kappa$-accessible. A flat pro-quasi-coherent pro-sheaf $\mathscr{F}$ on $\mathfrak{X}$ is $\kappa$-presentable as an object of $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ if and only if, for every closed subscheme $Z\subset\mathfrak{X}$, the quasi-coherent sheaf $\mathscr{F}^{(Z)}$ on $Z$ is locally $\kappa$-presentable (i. e., $\kappa$-presentable as an object of $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$, or equivalently, as an object of $X{\operatorname{\mathsf{--Qcoh}}}$).

###### Proof.

This is a far-reaching partial generalization of the discussion of accessibility of flat contramodules in [42, Corollary 7.5] and [35, Theorem 10.1]; cf. Example 3.1 above. Let $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}X_{\gamma}$ be a representation of $\mathfrak{X}$ by a directed diagram of concentrated schemes, indexed by a directed poset $\Gamma$ of cardinality at most $\mu$. Consider the Cartesian products of categories $\mathsf{K}=\prod_{\gamma\in\Gamma}X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ and $\mathsf{L}=\prod_{\gamma<\delta\in\Gamma}X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$. Here, in the construction of the category $\mathsf{L}$, the Cartesian product is taken over the set of all pairs of indices $(\gamma,\delta)\in\Gamma^{2}$ such that $\gamma<\delta$. Propositions 4.1 and 4.8 tell us that the categories $\mathsf{K}$ and $\mathsf{L}$ are $\kappa$-accessible, and provide a description of the full subcategories of $\kappa$-presentable objects in $\mathsf{K}$ and $\mathsf{L}$.

Consider the following pair of functors $F$, $G\colon\mathsf{K}\rightrightarrows\mathsf{L}$. To a collection of flat quasi-coherent sheaves $(\mathcal{F}_{\gamma})_{\gamma\in\Gamma}\in\mathsf{K}$, the functor $F$ assigns the collection of flat quasi-coherent sheaves $(\mathcal{H}_{\gamma\delta})_{\gamma<\delta\in\Gamma}\in\mathsf{L}$ with $\mathcal{H}_{\gamma\delta}=\mathcal{F}_{\gamma}$ for all $\gamma<\delta\in\Gamma$. To the same collection of flat quasi-coherent sheaves $(\mathcal{F}_{\gamma})_{\gamma\in\Gamma}\in\mathsf{K}$, the functor $G$ assigns the collection of flat quasi-coherent sheaves $(\mathcal{G}_{\gamma\delta})_{\gamma<\delta\in\Gamma}\in\mathsf{L}$ with $\mathcal{G}_{\gamma\delta}=i_{\gamma\delta}^{*}\mathcal{F}_{\delta}$ for all $\gamma<\delta\in\Gamma$. Here $i_{\gamma\delta}\colon X_{\gamma}\longrightarrow X_{\delta}$ is the notation for the transition morphism in the direct system of schemes $(X_{\gamma})_{\gamma\in\Gamma}$.

Notice that all directed colimits exist in the categories $\mathsf{K}$ and $\mathsf{L}$, and all of them are preserved by the functors $F$ and $G$. Furthermore, the functors $F$ and $G$ take $\kappa$-presentable objects of $\mathsf{K}$ to $\kappa$-presentable objects of $\mathsf{L}$. Take $\lambda$ to be the countable cardinal, $\lambda=\aleph_{0}$. Then the assumptions of Corollary 4.5 are satisfied for the pair of functors $F$, $G\colon\mathsf{K}\rightrightarrows\mathsf{L}$. Thus the isomorpher category $\mathsf{D}$ is $\kappa$-accessible, and we also obtain a description of $\kappa$-presentable objects in $\mathsf{D}$.

The isomorpher category $\mathsf{D}$ is a rough version of the category of flat pro-quasi-coherent pro-sheaves $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ as defined in Section 3.1, with an unimportant difference that only the closed subschemes $Z=X_{\gamma}\subset\mathfrak{X}$, $\gamma\in\Gamma$, are involved, and an important difference that the triple compatibility condition (iii) is not imposed. In order to impose the triple compatibility condition (iii) from Section 3.1, we use the equifier construction.

Consider the Cartesian product of categories $\mathsf{M}=\prod_{\beta<\gamma<\delta\in\Gamma}X_{\beta}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$, taken over the set of all triples of indices $(\beta,\gamma,\delta)\in\Gamma^{3}$ such that $\beta<\gamma<\delta$. Propositions 4.1 and 4.8 tell us that the category $\mathsf{M}$ is $\kappa$-accessible, and provide a description of the full subcategory of $\kappa$-presentable objects in $\mathsf{M}$.

Consider the following pair of functors $F$, $G\colon\mathsf{D}\rightrightarrows\mathsf{M}$. An object of $\mathsf{D}$ is a collection of flat quasi-coherent sheaves $(\mathcal{F}_{\gamma})_{\gamma\in\Gamma}\in\mathsf{K}$ together with a collection of isomorphisms $\theta_{\gamma\delta}\colon i_{\gamma\delta}^{*}\mathcal{F}_{\delta}\simeq\mathcal{F}_{\gamma}$ defined for all pairs of indices $\gamma<\delta\in\Gamma$. To such a datum, the functor $F$ assigns the collection of flat quasi-coherent sheaves $(\mathcal{H}_{\beta\gamma\delta})_{\beta<\gamma<\delta\in\Gamma}\in\mathsf{M}$ with $\mathcal{H}_{\beta\gamma\delta}=\mathcal{F}_{\beta}$ for all $\beta<\gamma<\delta\in\Gamma$. To the same datum, the functor $G$ assigns the collection of flat quasi-coherent sheaves $(\mathcal{G}_{\beta\gamma\delta})_{\beta<\gamma<\delta\in\Gamma}\in\mathsf{M}$ with $\mathcal{G}_{\beta\gamma\delta}=i_{\beta\delta}^{*}\mathcal{F}_{\delta}$ for all $\beta<\gamma<\delta\in\Gamma$.

Consider the following pair of natural transformations $\phi$, $\psi\colon F\rightrightarrows G$. Let $D=((\mathcal{F}_{\gamma})_{\gamma\in\Gamma},(\theta_{\gamma\delta})_{\gamma<\delta\in\Gamma})$ be an object of $\mathsf{D}$. For any triple of indices $\beta<\gamma<\delta\in\Gamma$, the corresponding component of the morphism $\phi_{D}\colon F(D)\longrightarrow G(D)$ is the isomorphism $\theta_{\beta\delta}^{-1}\colon\mathcal{F}_{\beta}\longrightarrow i^{*}_{\beta\delta}\mathcal{F}_{\delta}$. For the same triple of indices $\beta<\gamma<\delta\in\Gamma$, the corresponding component of the morphism $\psi_{D}\colon F(D)\longrightarrow G(D)$ is the isomorphism $\theta_{\beta\gamma}^{-1}\circ i^{*}_{\beta\gamma}(\theta_{\gamma\delta}^{-1})\colon\mathcal{F}_{\beta}\longrightarrow i^{*}_{\beta\delta}\mathcal{F}_{\delta}$.

Notice that all directed colimits exist in the categories $\mathsf{D}$ and $\mathsf{M}$, and all of them are preserved by the functors $F$ and $G$. Furthermore, the functors $F$ and $G$ take $\kappa$-presentable objects of $\mathsf{D}$ to $\kappa$-presentable objects of $\mathsf{M}$. Once again, we take $\lambda$ to be the countable cardinal, $\lambda=\aleph_{0}$. Then the assumptions of Proposition 4.3 are satisfied for the pair of functors $F$, $G\colon\mathsf{D}\rightrightarrows\mathsf{M}$. Thus the equifier category $\mathsf{E}$ is $\kappa$-accessible, and we also obtain a description of $\kappa$-presentable objects in $\mathsf{E}$.

Comparing the discussion in Section 3.1 with the constructions above, one can immediately see that the equifier category $\mathsf{E}$ is naturally equivalent to $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$. ∎

### 4.5. Accessibility for complexes

In this section we extend the result of Theorem 4.11 to complexes of flat pro-quasi-coherent pro-sheaves. The results that we obtain are a far-reaching partial generalization of the results about accessibility of various classes of complexes of flat contramodules from [35, Proposition 10.2 and Corollary 11.4]; cf. Example 3.1 above.

###### Theorem 4.12.

Let $\mu$ be an infinite cardinal, $\kappa\geq\aleph_{1}$, $\kappa>\mu$ be a regular cardinal, and $\mathfrak{X}$ be an (ind-concentrated) $\mu$-ind-scheme. Then the category $\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})$ of complexes in the additive category $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ is $\kappa$-accessible. A complex of flat pro-quasi-coherent pro-sheaves $\mathscr{F}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ on $\mathfrak{X}$ is $\kappa$-presentable as an object of $\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})$ if and only if all its terms $\mathscr{F}^{n}$,  $n\in\mathbb{Z}$, are $\kappa$-presentable as objects of $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$. Equivalently, a complex $\mathscr{F}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ is $\kappa$-presentable in $\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})$ if and only if, for every closed subscheme $Z\subset\mathfrak{X}$, the complex of flat quasi-coherent sheaves $\mathscr{F}^{{\text{\smaller\smaller\(\scriptstyle\bullet\)}}\,(Z)}$ on $Z$ is $\kappa$-presentable as an object of $\mathsf{Com}(Z{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})$.

###### Proof.

The proof is similar to that of Theorem 4.11 and using Proposition 4.9. One just needs to perform all the constructions from the proof of Theorem 4.11 working with complexes of (flat quasi-coherent) sheaves on the schemes $X_{\gamma}$ instead of just sheaves. Basically, the only difference is that, in the context of the proof of the present theorem, one needs to consider the Cartesian product categories $\mathsf{K}=\prod_{\gamma\in\Gamma}\mathsf{Com}(X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})$, $\mathsf{L}=\prod_{\gamma<\delta\in\Gamma}\mathsf{Com}(X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})$, and $\mathsf{M}=\prod_{\beta<\gamma<\delta\in\Gamma}\mathsf{Com}(X_{\beta}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})$.

Alternatively, the assertions of the theorem can be deduced from Theorem 4.11 by applying Proposition 4.6. ∎

###### Theorem 4.13.

Let $\mu$ be an infinite cardinal, $\kappa\geq\aleph_{1}$, $\kappa>\mu$ be a regular cardinal, and $\mathfrak{X}$ be an (ind-concentrated) $\mu$-ind-scheme. Then the category $\mathsf{Ac}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})$ of acyclic complexes in the exact category $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ is $\kappa$-accessible. A (pure) acyclic complex of flat pro-quasi-coherent pro-sheaves $\mathscr{F}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ on $\mathfrak{X}$ is $\kappa$-presentable as an object of $\mathsf{Ac}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})$ if and only if all its terms $\mathscr{F}^{n}$,  $n\in\mathbb{Z}$, are $\kappa$-presentable as objects of $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$. Equivalently, a complex $\mathscr{F}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ is $\kappa$-presentable in $\mathsf{Ac}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})$ if and only if, for every closed subscheme $Z\subset\mathfrak{X}$, the pure acyclic complex of flat quasi-coherent sheaves $\mathscr{F}^{{\text{\smaller\smaller\(\scriptstyle\bullet\)}}\,(Z)}$ on $Z$ is $\kappa$-presentable as an object of $\mathsf{Ac}(Z{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})$.

###### Proof.

Similar to the proofs of Theorems 4.11 and 4.12, and using Proposition 4.10. The only difference is that, in the context of the proof of the present theorem, one needs to consider the Cartesian product categories $\mathsf{K}=\prod_{\gamma\in\Gamma}\mathsf{Ac}(X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})$, $\mathsf{L}=\prod_{\gamma<\delta\in\Gamma}\mathsf{Ac}(X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})$, and $\mathsf{M}=\prod_{\beta<\gamma<\delta\in\Gamma}\mathsf{Ac}(X_{\beta}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})$. ∎

###### Remark 4.14.

Similarly to (and rather simpler than) Theorem 4.13, one can prove that, under the same assumptions, the category of (admissible) short exact sequences in $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ is $\kappa$-accessible, and its $\kappa$-presentable objects are the short exact sequences of $\kappa$-presentable objects of $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$. (See [36, Corollary 10.13] or [37, Proposition 4.6] for a similar result for flat modules.) In the terminology of the paper [37], this assertion can be restated by saying that $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ is a *locally $\kappa$-coherent exact category* (see [37, proof of Lemma 1.2]).

## 5. Deconstructibility and the Hill Lemma

### 5.1. Background on deconstructibility

We suggest the papers [48, Sections 1–2], [42, Section 4], [46, Section 7], [40, Section 1], the lecture notes [51, Section 3], and the book [29, Section B.2] as reference sources on deconstructibility in exact categories.

Let $\mathsf{K}$ be a category and $\lambda$ be an ordinal. A *$\lambda$-indexed chain* in $\mathsf{K}$ is a functor $\lambda\longrightarrow\mathsf{K}$, in the sense explained in Section 4.2. In other words, a $\lambda$-indexed chain is a directed diagram $(K_{i}\to K_{j})_{0\leq i<j<\lambda}$ of objects and morphisms in $\mathsf{K}$ indexed by the ordered set $\lambda$. A $\lambda$-indexed chain in $\mathsf{K}$ is said to be *smooth* if $K_{j}=\varinjlim_{i<j}K_{i}$ in $\mathsf{K}$ for all limit ordinals $0<j<\lambda$.

Let $\mathsf{E}$ be an exact category. A *$\lambda$-indexed filtration* $(F_{i})_{0\leq i\leq\lambda}$ (on the object $F=F_{\lambda}$) in $\mathsf{E}$ is a smooth $(\lambda+\penalty 1)$-indexed chain in $\mathsf{E}$ such that $F_{0}=F$ and the transition morphisms $F_{i}\longrightarrow F_{i+1}$ are admissible monomorphisms for all $0\leq i<\lambda$.

If this is the case, denote by $S_{i}\in\mathsf{E}$,  $0\leq i<\lambda$, the cokernels of the admissible monomorphisms $F_{i}\longrightarrow F_{i+1}$. Then the object $F=F_{\lambda}$ is said to be *filtered by* the objects $S_{i}$ in $\mathsf{E}$. In a different terminology, the object $F$ is said to be a *transfinitely iterated extension* (*in the sense of the directed colimit*) of the objects $\{S_{i}\}_{0\leq i<\lambda}$.

Let $\mathsf{S}\subset\mathsf{E}$ be a class of objects. The class of all objects (that can be) filtered by (objects isomorphic to) objects from $\mathsf{S}$ in $\mathsf{E}$ is denoted by $\mathsf{Fil}(\mathsf{S})\subset\mathsf{E}$. A class of objects $\mathsf{F}\subset\mathsf{E}$ is said to be *deconstructible* if there exists a *set* (rather than a proper class) of objects $\mathsf{S}\subset\mathsf{E}$ such that $\mathsf{F}=\mathsf{Fil}(\mathsf{S})$.

### 5.2. Background on the Hill lemma in Grothendieck categories

The material of this section is an extraction from the paper [50].

Let $\kappa$ be a regular cardinal. Given a category $\mathsf{K}$ with $\kappa$-directed colimits, an object $K\in\mathsf{K}$ is said to be *$\kappa$-generated* if the functor $\Mor_{\mathsf{K}}(K,{-})\colon\mathsf{K}\longrightarrow\mathsf{Sets}$ preserves the colimits of all the $\kappa$-directed *diagrams of monomorphisms* in $\mathsf{K}$. In a locally $\kappa$-presentable abelian category $\mathsf{K}$, an object is $\kappa$-generated if and only if it is an epimorphic image of a $\kappa$-presentable object [1, Proposition 1.69], [50, Lemma A.3].

For any Grothendieck category $\mathsf{K}$, there exists a regular cardinal $\kappa$ such that the category $\mathsf{K}$ is $\kappa$-presentable [50, Lemma A.1]. If this is the case, then the classes of $\rho$-generated and $\rho$-presentable objects are closed under extensions in $\mathsf{K}$ for every regular cardinal $\rho\geq\kappa$  [50, Lemma A.4].

As the class of $\rho$-presentable objects is preserved by colimits of $\rho$-small diagrams (in any category with $\rho$-directed colimits) [1, Proposition 1.16], it follows that the class of $\rho$-presentable objects in $\mathsf{K}$ is closed under transfinitely iterated extensions indexed by ordinals $\lambda<\rho$  [50, Corollary A.5].

A *complete lattice* $L$ is a poset where every subset has a least upper bound (the *join*) and a greatest lower bound (the *meet*). A *complete sublattice* in a lattice $L$ is a subset of $L$ closed under the joins and the meets of all subsets. A *homomorphism* of complete lattices is a map preserving all the joins and the meets.

Given a set $\Lambda$, we denote by $P(\Lambda)=(P(\Lambda),\cup,\cap)$ the complete lattice of all subsets of $\Lambda$ (ordered by inclusion). Given a complete, cocomplete abelian category $\mathsf{K}$ and an object $M\in\mathsf{K}$, we denote by $\mathrm{Sub}(M)=(\mathrm{Sub}(M),\Sigma,\cap)$ the complete lattice of all subobjects of $M$ (ordered by inclusion).

###### Theorem 5.1.

Let $\kappa$ be a regular cardinal and $\mathsf{K}$ be a locally $\kappa$-presentable Grothendieck abelian category. Let $\lambda$ be an ordinal and $M\in\mathsf{K}$ be an object endowed with a $\lambda$-indexed filtration $(M_{i}\subset M)_{0\leq i\leq\lambda}$ such that the successive quotient objects $S_{i}=M_{i+1}/M_{i}$ are $\kappa$-presentable in $\mathsf{K}$ for all $0\leq i<\lambda$. Then there exists a complete sublattice $L\subset P(\lambda)$ and a map $\ell\colon L\longrightarrow\mathrm{Sub}(M)$ with the following properties:

- (H1) For every ordinal $0\leq\alpha\leq\lambda$ viewed as a subset $\alpha\subset\lambda$, one has $\alpha\in L$ and $\ell(\alpha)=M_{\alpha}$.

- (H2) The map $\ell$ is a homomorphism of complete lattices. So $\ell$ takes the unions of arbitrary families of subsets of $\lambda$ belonging to $L$ to the sums of subobjects in $M$, and the intersections of arbitrary families of subsets of $\lambda$ belonging to $L$ to the intersections of subobjects in $M$.

- (H3) For any two subsets $A$, $B\subset\lambda$ such that $A$, $B\in L$ and $A\subset B$, the object $N=\ell(B)/\ell(A)\in\mathsf{K}$ has a filtration $(N_{j})_{0\leq j\leq\nu}$ indexed by some ordinal $\nu$ endowed with a bijection $b\colon B\setminus A\longrightarrow\nu$ such that there is an isomorphism $M_{i+1}/M_{i}\simeq N_{b(i)+1}/N_{b(i)}$ in $\mathsf{K}$ for every $i\in B\setminus A$.

- (H4) For any $\kappa$-generated subobject $K\subset M$, there exists a subset $C\subset\lambda$,  $C\in L$, with the cardinality of $C$ smaller than $\kappa$, such that $K\subset\ell(C)\subset M$.

###### Proof.

This is the statement of the Hill lemma in Grothendieck categories [50, Theorem 2.1]. ∎

Given a class of objects $\mathsf{F}$ in an additive category $\mathsf{K}$, we denote by $\mathsf{F}^{\oplus}\subset\mathsf{K}$ the class of all direct summands of objects from $\mathsf{F}$ in $\mathsf{K}$.

Let $\kappa$ be a regular cardinal and $\mathsf{K}$ be a locally $\kappa$-presentable Grothendieck category. A class of objects $\mathsf{F}\subset\mathsf{K}$ is said to be *$\kappa$-deconstructible* if $\mathsf{F}=\mathsf{Fil}(\mathsf{S})\subset\mathsf{K}$ for some set of $\kappa$-presentable objects $\mathsf{S}$ in $\mathsf{K}$.

###### Proposition 5.2.

Let $\kappa\geq\aleph_{1}$ be an uncountable regular cardinal and $\mathsf{K}$ be a locally $\kappa$-presentable Grothendieck category. Then, for any $\kappa$-deconstructible class of objects $\mathsf{F}\subset\mathsf{K}$, the class of objects $\mathsf{F}^{\oplus}\subset\mathsf{K}$ is also $\kappa$-deconstructible.

###### Proof.

This is [50, Proposition 2.9(1)]. ∎

Given an exact category $\mathsf{K}$ and a full subcategory $\mathsf{E}\subset\mathsf{K}$ closed under extensions in $\mathsf{K}$, we always endow $\mathsf{E}$ with the inherited exact category structure. We also endow the category of complexes $\mathsf{Com}(\mathsf{K})$ with the *termwise exact structure*; so a short sequence of complexes in $\mathsf{K}$ is (admissible) exact if and only if it is exact in every degree. Then the termwise exact structure on $\mathsf{Com}(\mathsf{E})$ is inherited from the termwise exact structure from $\mathsf{Com}(\mathsf{K})$.

For an abelian category $\mathsf{K}$ endowed with the abelian exact structure, the termwise exact structure on $\mathsf{Com}(\mathsf{K})$ coincides with the abelian exact structure.

###### Proposition 5.3.

Let $\kappa\geq\aleph_{1}$ be an uncountable regular cardinal and $\mathsf{K}$ be a locally $\kappa$-presentable Grothendieck category. Let $\mathsf{F}\subset\mathsf{K}$ be a $\kappa$-deconstructible class of objects in $\mathsf{K}$ (viewed as a full subcategory in $\mathsf{K}$). Then the class of objects $\mathsf{Com}(\mathsf{F})$ is $\kappa$-deconstructible in the Grothendieck category $\mathsf{Com}(\mathsf{K})$.

###### Proof.

This is [50, Proposition 4.3]. It only needs to be mentioned that the Grothendieck category $\mathsf{Com}(\mathsf{K})$ is locally $\kappa$-presentable, and the $\kappa$-presentable objects of $\mathsf{Com}(\mathsf{K})$ are precisely all the complexes of $\kappa$-presentable objects in $\mathsf{K}$, by Lemma 4.7 above. ∎

###### Proposition 5.4.

Let $\kappa\geq\aleph_{1}$ be an uncountable regular cardinal and $\mathsf{K}$ be a locally $\kappa$-presentable Grothendieck category. Let $\mathsf{F}\subset\mathsf{K}$ be a $\kappa$-deconstructible class of objects in $\mathsf{K}$ (viewed as a full subcategory in $\mathsf{K}$ with the inherited exact structure). Then the class of objects $\mathsf{Ac}(\mathsf{F})$ is $\kappa$-deconstructible in the Grothendieck category $\mathsf{Com}(\mathsf{K})$.

###### Proof.

This is [50, Proposition 4.4]. ∎

### 5.3. Background on deconstructibility over schemes

Let $\kappa$ be a cardinal and $X$ be a scheme with an affine open covering $X=\bigcup_{\alpha}U_{\alpha}$. We will say that the affine open covering $X=\bigcup_{\alpha}U_{\alpha}$ *can be extended to a $\kappa$-small affine open covering of the intersections* if there exists an affine open covering $X=\bigcup_{\xi\in\Xi}U_{\xi}$ of the scheme $X$ such that

- the set of indices $\{\alpha\}$ is a subset of $\Xi$;

- for any two indices $\upsilon^{\prime}$, $\upsilon^{\prime\prime}\in\Xi$, the intersection $U_{\upsilon^{\prime}}\cap U_{\upsilon^{\prime\prime}}\subset X$ is the union of those open subschemes $U_{\xi}$,  $\xi\in\Xi$, that are contained in $U_{\upsilon^{\prime}}\cap U_{\upsilon^{\prime\prime}}$;

- the cardinality of the set of indices $\Xi$ is smaller than $\kappa$.

One can easily see that any finite affine open covering of a concentrated scheme can be extended to a countable (i. e., $\aleph_{1}$-small) affine open covering of the intersections. In fact, the same applies to any countable affine open covering of a countably quasi-compact countably quasi-separated scheme in the sense of [46, Section 4]. Moreover, given a regular cardinal $\kappa$, a scheme $X$ admits an affine open covering that can be extended to a $\kappa$-small affine open covering of the intersections if and only if the scheme $X$ is $\kappa$-quasi-compact and $\kappa$-quasi-separated in the sense of [46, Remark 4.6].

###### Proposition 5.5.

Let $\kappa\geq\aleph_{1}$ be an uncountable regular cardinal and $X$ be a scheme with an affine open covering $X=\bigcup_{\alpha}U_{\alpha}$ that can be extended to a $\kappa$-small affine open covering of the intersections. Suppose that we are given, for every index $\alpha$, a $\kappa$-deconstructible class of modules $\mathsf{F}_{\alpha}\subset\mathcal{O}_{X}(U_{\alpha}){\operatorname{\mathsf{--Mod}}}$. Denote by $\mathsf{F}_{X}\subset X{\operatorname{\mathsf{--Qcoh}}}$ the class of all quasi-coherent sheaves $\mathcal{F}$ on $X$ such that $\mathcal{F}(U_{\alpha})\in\mathsf{F}_{\alpha}$ for every index $\alpha$. Then the class $\mathsf{F}_{X}$ is $\kappa$-deconstructible in $X{\operatorname{\mathsf{--Qcoh}}}$.

###### Proof.

This is essentially [15, Notation 3.12 and Theorem 3.13]. To arrive at our formulation of this result from [15], one needs to use the facts that the Grothendieck category $X{\operatorname{\mathsf{--Qcoh}}}$ is locally $\kappa$-presentable, and a quasi-coherent sheaf on $X$ is $\kappa$-presentable as an object of $X{\operatorname{\mathsf{--Qcoh}}}$ if and only if it is locally $\kappa$-presentable; this is essentially [46, Remark 4.6]. For another formulation of a comparable assertion, see [29, Lemma B.3.5]. ∎

###### Corollary 5.6.

In the context and notation of Proposition 5.5, consider the Grothendieck category $\mathsf{Com}(X{\operatorname{\mathsf{--Qcoh}}})$ of complexes of quasi-coherent sheaves on $X$ and the class $\mathsf{Com}(\mathsf{F}_{X})\subset\mathsf{Com}(X{\operatorname{\mathsf{--Qcoh}}})$ of all complexes with the terms belonging to $\mathsf{F}_{X}$. Then the class $\mathsf{Com}(\mathsf{F}_{X})$ is $\kappa$-deconstructible in $\mathsf{Com}(X{\operatorname{\mathsf{--Qcoh}}})$.

###### Proof.

Compare Propositions 5.3 and 5.5. ∎

###### Corollary 5.7.

In the context and notation of Proposition 5.5, consider the Grothendieck category $\mathsf{Com}(X{\operatorname{\mathsf{--Qcoh}}})$ and the class $\mathsf{Ac}(\mathsf{F}_{X})\subset\mathsf{Com}(X{\operatorname{\mathsf{--Qcoh}}})$ of all acyclic complexes of quasi-coherent sheaves on $X$ with the terms belonging to $\mathsf{F}_{X}$ and the sheaves of cocycles also belonging to $\mathsf{F}_{X}$. Then the class $\mathsf{Ac}(\mathsf{F}_{X})$ is $\kappa$-deconstructible in $\mathsf{Com}(X{\operatorname{\mathsf{--Qcoh}}})$.

###### Proof.

Compare Propositions 5.4 and 5.5. ∎

###### Lemma 5.8.

(a) Let $\kappa\geq\aleph_{1}$ be an uncountable regular cardinal and $R$ be an associative ring of cardinality smaller than $\kappa$. Then the class of all flat left $R$-modules $R{\operatorname{\mathsf{--Mod}}}_{\mathsf{fl}}$ is $\kappa$-deconstructible in $R{\operatorname{\mathsf{--Mod}}}$.

(b) Let $R$ be a commutative ring. Then the class of all very flat $R$-modules $R{\operatorname{\mathsf{--Mod}}}_{\mathsf{vfl}}$ is $\aleph_{1}$-deconstructible in $R{\operatorname{\mathsf{--Mod}}}$.

###### Proof.

Part (a) is [6, Lemma 1 and proof of Proposition 2]. Part (b) is [49, Lemma 2.2] (the assertion follows from [29, Corollary 1.1.4], see the discussion in Section 3.3 above, by virtue of Proposition 5.2). ∎

###### Corollary 5.9.

Let $\kappa\geq\aleph_{1}$ be an uncountable regular cardinal and $X$ be a scheme with an affine open covering $X=\bigcup_{\alpha}U_{\alpha}$ that can be extended to a $\kappa$-small affine open covering of the intersections. In this setting:

(a) Assume that the cardinalities of all the rings $\mathcal{O}_{X}(U_{\alpha})$ are smaller than $\kappa$. Then the class $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ of all flat quasi-coherent sheaves on $X$ is $\kappa$-deconstructible in $X{\operatorname{\mathsf{--Qcoh}}}$.

(b) The class $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{vfl}}$ of all very flat quasi-coherent sheaves on $X$ is $\kappa$-deconstructible in $X{\operatorname{\mathsf{--Qcoh}}}$.

###### Proof.

This was mentioned, in some form, in [29, proof of Lemma 5.1.1]. To prove the corollary, compare Proposition 5.5 with Lemma 5.8. ∎

###### Corollary 5.10.

Let $\kappa\geq\aleph_{1}$ be an uncountable regular cardinal and $X$ be a scheme with an affine open covering $X=\bigcup_{\alpha}U_{\alpha}$ that can be extended to a $\kappa$-small affine open covering of the intersections. In this setting:

(a) Assume that the cardinalities of all the rings $\mathcal{O}_{X}(U_{\alpha})$ are smaller than $\kappa$. Then the class $\mathsf{Com}(X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})$ of all complexes of flat quasi-coherent sheaves on $X$ is $\kappa$-deconstructible in $\mathsf{Com}(X{\operatorname{\mathsf{--Qcoh}}})$.

(b) The class $\mathsf{Com}(X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{vfl}})$ of all complexes of very flat quasi-coherent sheaves on $X$ is $\kappa$-deconstructible in $\mathsf{Com}(X{\operatorname{\mathsf{--Qcoh}}})$.

###### Proof.

This was mentioned, in some form, in [29, proof of Lemma 5.1.9]. To prove the corollary, compare Corollary 5.6 with Lemma 5.8. ∎

###### Corollary 5.11.

Let $\kappa\geq\aleph_{1}$ be an uncountable regular cardinal and $X$ be a scheme with an affine open covering $X=\bigcup_{\alpha}U_{\alpha}$ that can be extended to a $\kappa$-small affine open covering of the intersections. In this setting:

(a) Assume that the cardinalities of all the rings $\mathcal{O}_{X}(U_{\alpha})$ are smaller than $\kappa$. Then the class $\mathsf{Ac}(X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})$ of all acyclic complexes of flat quasi-coherent sheaves on $X$ with flat quasi-coherent sheaves of cocycles is $\kappa$-deconstructible in $\mathsf{Com}(X{\operatorname{\mathsf{--Qcoh}}})$.

(b) The class $\mathsf{Ac}(X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{vfl}})$ of all acyclic complexes of very flat quasi-coherent sheaves on $X$ with very flat quasi-coherent sheaves of cocycles is $\kappa$-deconstructible in $\mathsf{Com}(X{\operatorname{\mathsf{--Qcoh}}})$.

###### Proof.

This was also mentioned, in some form, in [29, proof of Lemma 5.1.1]. To prove the corollary, compare Corollary 5.7 with Lemma 5.8. ∎

### 5.4. Deconstructing flat and very flat pro-quasi-coherent pro-sheaves

We start with a simple category-theoretic lemma. Given a regular cardinal $\kappa$, a cocomplete abelian category $\mathsf{K}$ is said to be *locally $\kappa$-generated* if $\mathsf{K}$ has a set of generators consisting of $\kappa$-generated objects. For example, any locally $\kappa$-presentable abelian category is locally $\kappa$-generated.

In any locally $\kappa$-generated cocomplete abelian category, the functors of $\kappa$-directed colimits are exact. This is a version of [46, Corollary 9.6] for an arbitrary regular cardinal $\kappa$ in place of the countable cardinal, provable in the same way. Alternatively, instead of using this fact, one could simply assume the category $\mathsf{L}$ in part (b) of the next lemma to be Grothendieck, which is sufficient for our purposes.

###### Lemma 5.12.

(a) Let $\mathsf{K}$ be locally $\kappa$-generated cocomplete abelian category. Let $N\subset M\in\mathsf{K}$ be an object with a subobject such that the quotient object $M/N$ is $\kappa$-generated. Then there exists a $\kappa$-generated subobject $K\subset M$ such that $M=N+K$.

(b) Let $\mathsf{K}$ and $\mathsf{L}$ be locally $\kappa$-generated cocomplete abelian categories and $F\colon\mathsf{K}\longrightarrow\mathsf{L}$ be a functor preserving epimorphisms and $\kappa$-directed colimits. Let $N\subset M\in\mathsf{K}$ be an object with a subobject, and let $H\subset F(M/N)\in\mathsf{L}$ be a $\kappa$-generated subobject in $F(M/N)$. Then there exists a $\kappa$-generated subobject $K\subset M$ such that the image of the induced morphism $F(K)\longrightarrow F(M/N)$ contains $H$.

###### Proof.

Let us prove part (b). By assumption, there exists a set $\Xi$ and a $\Xi$-indexed family of $\kappa$-generated objects $S_{\xi}\in\mathsf{K}$ together with a morphism $f_{\xi}\colon S_{\xi}\longrightarrow M$ for each $\xi\in\Xi$ such that the induced morphism $f\colon\coprod_{\xi\in\Xi}S_{\xi}\longrightarrow M$ is an epimorphism in $\mathsf{K}$. Denote by $\Upsilon$ the poset of all subsets of $\Xi$ of cardinality smaller than $\kappa$, ordered by inclusion. Put $K_{\upsilon}=\coprod_{\xi\in\upsilon}S_{\xi}$ for every $\upsilon\in\Upsilon$. Then $\Upsilon$ is $\kappa$-directed poset, $K_{\upsilon}\in\mathsf{K}$ are $\kappa$-generated objects, and $\coprod_{\xi\in\Xi}S_{\xi}=\varinjlim_{\upsilon\in\Upsilon}K_{\upsilon}$.

So we have an epimorphism $f\colon\varinjlim_{\upsilon\in\Upsilon}K_{\upsilon}\longrightarrow M$ in $\mathsf{K}$, and it follows that $F(f)\colon\varinjlim_{\upsilon\in\Upsilon}F(K_{\upsilon})\longrightarrow F(M)$ is an epimorphism in $\mathsf{L}$. The morphism $F(M)\longrightarrow F(M/N)$ is an epimorphism in $\mathsf{L}$, too. Denote by $L_{\upsilon}\subset F(M/N)$ the image of the morphism $F(K_{\upsilon})\longrightarrow F(M/N)$. Then the epimorphism $\varinjlim_{\upsilon\in\Upsilon}F(K_{\upsilon})\longrightarrow F(M/N)$ factorizes as $\varinjlim_{\upsilon\in\Upsilon}F(K_{\upsilon})\longrightarrow\varinjlim_{\upsilon\in\Upsilon}L_{\upsilon}\longrightarrow F(M/N)$.

By a suitable version of [46, Proposition 9.5], the morphism $\varinjlim_{\upsilon\in\Upsilon}L_{\upsilon}\longrightarrow F(M/N)$ is a monomorphism. Thus the morphism $\varinjlim_{\upsilon\in\Upsilon}L_{\upsilon}\longrightarrow F(M/N)$ is actually an isomorphism. Consider the intersections of subobjects $L_{\upsilon}\cap H$ in $F(M/N)$. By suitable versions of [46, Proposition 9.5] and [26, Proposition III.1.2], it follows that the morphism $\varinjlim_{\upsilon\in\Upsilon}(L_{\upsilon}\cap H)\longrightarrow H$ is an isomorphism. Since the object $H$ is $\kappa$-generated and the poset $\Upsilon$ is $\kappa$-directed, we can conclude that there exists $\upsilon\in\Upsilon$ such that $H=L_{\upsilon}\cap H$. In other words, we have $H\subset L_{\upsilon}$. It remains to denote by $K$ the image of the morphism $K_{\upsilon}\longrightarrow M$.

Part (a) is a special case of part (b) for the categories $\mathsf{K}=\mathsf{L}$, the identity functor $F=\mathrm{Id}$, and the subobject $H=M/N$. ∎

The definition of a *$\mu$-ind-scheme* for an infinite cardinal $\mu$ was given in Section 4.4. Given an ind-scheme $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}X_{\gamma}$ and a flat pro-quasi-coherent pro-sheaf $\mathscr{F}$ on $\mathfrak{X}$, we denote by $\mathscr{F}^{(\gamma)}=\mathscr{F}^{(X_{\gamma})}\in X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ the inverse images of $\mathscr{F}$ to $X_{\gamma}$.

Let us extend our terminology of “$\kappa$-deconstructible classes” to $\kappa$-accessible exact categories. Let $\kappa$ be a regular cardinal and $\mathsf{E}$ be an exact category whose underlying (additive) category $\mathsf{E}$ is $\kappa$-accessible. Then we will say that a class of objects $\mathsf{F}\subset\mathsf{E}$ is *$\kappa$-deconstructible* if $\mathsf{F}=\mathsf{Fil}(\mathsf{S})$, where $\mathsf{S}$ is a set of objects in $\mathsf{E}$ and all the objects from $\mathsf{S}$ are $\kappa$-presentable in $\mathsf{E}$.

The following theorem is the first main result of Section 5.

###### Theorem 5.13.

Let $\kappa\geq\aleph_{1}$ be an uncountable regular cardinal and $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}X_{\gamma}$ be an ind-scheme represented by a directed diagram of concentrated schemes indexed by a directed poset $\Gamma$ of cardinality smaller than $\kappa$. Suppose that we are given, for every index $\gamma\in\Gamma$, a class of flat quasi-coherent sheaves $\mathsf{F}_{\gamma}\subset X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ on $X_{\gamma}$ such that the class $\mathsf{F}_{\gamma}$ is $\kappa$-deconstructible in $X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}$ (or equivalently, in $X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$). Denote by $\mathsf{F}_{\mathfrak{X}}\subset\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ the class of all flat pro-quasi-coherent pro-sheaves $\mathscr{F}$ on $\mathfrak{X}$ such that $\mathscr{F}^{(\gamma)}\in\mathsf{F}_{\gamma}$ for every index $\gamma\in\Gamma$. Then the class $\mathsf{F}_{\mathfrak{X}}$ is $\kappa$-deconstructible in $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$.

###### Proof.

This is a far-reaching partial generalization of the discussion of deconstructibility of classes of contramodules in [42, Corollary 7.6 and Examples 7.12(2–3)]; cf. Examples 3.1 and 3.2 above. We refer to Theorem 4.11 for the underlying assertion that the category $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ is $\kappa$-accessible, and for the description of the $\kappa$-presentable objects of $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$. The proof of the theorem is based on the Hill lemma in the Grothendieck categories $X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}$ (Theorem 5.1).

To begin with, recall our usual notation $i_{\gamma\delta}\colon X_{\gamma}\longrightarrow X_{\delta}$,  $\gamma<\delta\in\Gamma$, for the transition morphisms in the directed diagram of schemes $(X_{\gamma})_{\gamma\in\Gamma}$.

Denote by $\mathsf{S}_{\gamma}\subset X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ the class (up to isomorphism, a set) of all $\kappa$-presentable objects in the class $\mathsf{F}_{\gamma}\subset X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$. Denote by $\mathsf{S}_{\mathfrak{X}}$ the class (up to isomorphism, a set) of all flat pro-quasi-coherent pro-sheaves $\mathscr{S}$ on $\mathfrak{X}$ such that $\mathscr{S}^{(\gamma)}\in\mathsf{S}_{\gamma}$ for all $\gamma\in\Gamma$. We claim that $\mathsf{F}_{\mathfrak{X}}=\mathsf{Fil}(\mathsf{S}_{\mathfrak{X}})$. The inclusion $\mathsf{Fil}(\mathsf{S}_{\mathfrak{X}})\subset\mathsf{F}_{\mathfrak{X}}$ is obvious; our task is to prove that $\mathsf{F}_{\mathfrak{X}}\subset\mathsf{Fil}(\mathsf{S}_{\mathfrak{X}})$.

More specifically, let $\mathscr{F}\in\mathsf{F}_{\mathfrak{X}}$ be a flat pro-quasi-coherent pro-sheaf and $\lambda$ be an ordinal such that, for every $\gamma\in\Gamma$, we have a $\lambda$-indexed filtration $(G^{(\gamma)}_{i}\mathscr{F}^{(\gamma)})_{0\leq i\leq\lambda}$ on $\mathscr{F}^{(\gamma)}$ with the successive quotients $G^{(\gamma)}_{i+1}\mathscr{F}^{(\gamma)}/G^{(\gamma)}_{i}\mathscr{F}^{(\gamma)}$, $0\leq i<\lambda$, belonging to $\mathsf{S}_{\gamma}$. We will construct a filtration $(G^{(\mathfrak{X})}_{\alpha}\mathscr{F})_{0\leq\alpha\leq\lambda}$ on the object $\mathscr{F}$ of the exact category $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ with the successive quotients $G^{(\mathfrak{X})}_{\alpha+1}\mathscr{F}/G^{(\mathfrak{X})}_{\alpha}\mathscr{F}$, $0\leq\alpha<\lambda$, belonging to $\mathsf{S}_{\mathfrak{X}}$.

For this purpose, for each index $\gamma\in\Gamma$, we consider the complete lattice $L_{\gamma}\subset P(\lambda)$ and the homomorphism of complete lattices $\ell_{\gamma}\colon L_{\gamma}\longrightarrow\mathrm{Sub}(\mathscr{F}^{(\gamma)})$ provided by Theorem 5.1 for the filtration $(G^{(\gamma)}_{i}\mathscr{F}^{(\gamma)})_{0\leq i\leq\lambda}$ on the object $\mathscr{F}^{(\gamma)}$ of the Grothendieck category $X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}$. Recall that the category $X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}$ is locally finitely presentable (hence locally $\kappa$-presentable) by [18, 0.5.2.5 and Corollaire I.6.9.12] or [21, Definition Tag 01BN and Lemma Tag 01PJ or 01PK], since $X_{\gamma}$ is a concentrated scheme by assumption. Even more specifically, for every ordinal $0\leq\alpha\leq\lambda$ and every index $\gamma\in\Gamma$, we will construct a subset $D_{\alpha}^{\gamma}\subset\lambda$,  $D_{\alpha}^{\gamma}\in L_{\gamma}$, for which we will have $(G^{(\mathfrak{X})}_{\alpha}\mathscr{F})^{(\gamma)}=\ell_{\gamma}(D_{\alpha}^{\gamma})\subset\mathscr{F}^{(\gamma)}$ and $D_{\alpha}^{\gamma}\subset D_{\beta}^{\gamma}$ for all $0\leq\alpha\leq\beta\leq\lambda$.

We proceed by transfinite induction on the ordinals $0\leq\alpha\leq\lambda$. For $\alpha=0$, put $D_{\alpha}^{\gamma}=\varnothing$ for all $\gamma\in\Gamma$; so $G^{(\mathfrak{X})}_{0}\mathscr{F}=0$. For a limit ordinal $0<\beta\leq\lambda$, put $D_{\beta}^{\gamma}=\bigcup_{\alpha<\beta}D_{\alpha}^{\gamma}$ for all $\gamma\in\Gamma$; so $G^{(\mathfrak{X})}_{\beta}\mathscr{F}=\varinjlim_{\alpha<\beta}G^{(\mathfrak{X})}_{\alpha}\mathscr{F}$, as required. A nontrivial construction is needed in the case of a successor ordinal $\beta=\alpha+1\leq\lambda$.

For all ordinals $0\leq\alpha\leq\lambda$ and all indices $\gamma\in\Gamma$, we will have $\alpha\subset D_{\alpha}^{\gamma}$ (where $\alpha$ is viewed as a subset of $\lambda$). Now, it order to pass from $\alpha$ to $\beta=\alpha+1$, we start with setting $E_{0}^{\gamma}=D_{\alpha}^{\gamma}\cup\beta$ for all $\gamma\in\Gamma$. So the complement $E_{0}^{\gamma}\setminus D_{\alpha}^{\gamma}$ is either empty or a singleton set.

Let $\mu$ be the cardinality of $\Gamma$ (or the countable cardinality if $\Gamma$ is finite). So we have $\mu<\kappa$. Pick a map of sets $\psi\colon\mu\longrightarrow\Gamma$ such that, for every $\gamma\in\Gamma$, the subset $\psi^{-1}(\gamma)\subset\mu$ is cofinal in $\mu$. For example, it suffices to make $\psi$ the first coordinate of a surjective map $(\psi,\phi)\colon\mu\longrightarrow\Gamma\times\mu$.

Proceeding by secondary transfinite induction on ordinals $1\leq j\leq\mu$, for every index $\gamma\in\Gamma$ we will construct a subset $E_{j}^{\gamma}\subset\lambda$,  $E_{j}^{\gamma}\in L_{\gamma}$. The following properties will be preserved throughout the construction of the sets $E_{j}^{\gamma}$. For all $0\leq j\leq k\leq\mu$ and all $\gamma\in\Gamma$, we will have $D_{\alpha}^{\gamma}\subset E_{j}^{\gamma}\subset E_{k}^{\gamma}$, and the cardinality of the complement $E_{j}^{\gamma}\setminus D_{\alpha}^{\gamma}$ will be smaller than $\kappa$.

For a limit ordinal $0<k\leq\mu$, put $E_{k}^{\gamma}=\bigcup_{j<k}E_{j}^{\gamma}$ for every $\gamma\in\Gamma$. Once again, a substantial construction is needed in the case of a successor ordinal $k=j+1<\mu$.

Put $\mathcal{H}_{j}^{\gamma}=\ell_{\gamma}(E_{j}^{\gamma})\subset\mathscr{F}^{(\gamma)}$ for every $\gamma\in\Gamma$, and $\gamma_{j}=\psi(j)$. By assertion (H3) of Theorem 5.1, the quasi-coherent sheaves $\mathcal{H}_{j}^{\gamma}$ and $\mathscr{F}^{(\gamma)}/\mathcal{H}_{j}^{\gamma}$ on $X_{\gamma}$ are flat for all $\gamma\in\Gamma$ (since so are the quasi-coherent sheaves $G^{(\gamma)}_{i+1}\mathscr{F}^{(\gamma)}/G^{(\gamma)}_{i}\mathscr{F}^{(\gamma)}$ for all $0\leq i<\lambda$).

Furthermore, we have $(G^{(\mathfrak{X})}_{\alpha}\mathscr{F})^{(\gamma)}\subset\mathcal{H}_{j}^{\gamma}$ (since $D_{\alpha}^{\gamma}\subset E_{j}^{\gamma}$). By virtue of the same assertion (H3), we also know that the quasi-coherent sheaf $\mathcal{H}_{j}^{\gamma}/((G^{(\mathfrak{X})}_{\alpha}\mathscr{F})^{(\gamma)})$ on $X_{\gamma}$ is (locally) $\kappa$-presentable, since the cardinality of $E_{j}^{\gamma}\setminus D_{\alpha}^{\gamma}$ is smaller than $\kappa$.

Given an index $\gamma\in\Gamma$, we consider four cases.

Case I: $\gamma=\gamma_{j}$. In this case, we put $E_{k}^{\gamma_{j}}=E_{j}^{\gamma_{j}}$.

Case II: the elements $\gamma$ and $\gamma_{j}$ are incomparable in $\Gamma$ ($\gamma\not>\gamma_{j}$ and $\gamma\not<\gamma_{j}$). In this case, we also put $E_{k}^{\gamma}=E_{j}^{\gamma}$.

Case III: $\gamma<\gamma_{j}$. So we have the transition morphism of schemes $i_{\gamma,\gamma_{j}}\colon X_{\gamma}\longrightarrow X_{\gamma_{j}}$. Applying the inverse image functor $i^{*}_{\gamma,\gamma_{j}}\colon X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}\longrightarrow X_{\gamma_{j}}{\operatorname{\mathsf{--Qcoh}}}$, we obtain a quasi-coherent subsheaf $i_{\gamma,\gamma_{j}}^{*}\mathcal{H}_{j}^{\gamma_{j}}\subset\mathscr{F}^{(\gamma)}$.

Furthermore, $G^{(\mathfrak{X})}_{\alpha}\mathscr{F}$ is a flat pro-quasi-coherent pro-sheaf on $\mathfrak{X}$ (and an admissible subobject of $\mathscr{F}$) by the assumption of induction on $\alpha$. So we have $i^{*}_{\gamma,\gamma_{j}}((G^{(\mathfrak{X})}_{\alpha}\mathscr{F})^{(\gamma_{j})})=(G^{(\mathfrak{X})}_{\alpha}\mathscr{F})^{(\gamma)}$. It follows that

$$\bigl(i_{\gamma,\gamma_{j}}^{*}\mathcal{H}_{j}^{\gamma_{j}}\bigr)\big/(G^{(\mathfrak{X})}_{\alpha}\mathscr{F})^{(\gamma)}\simeq i_{\gamma,\gamma_{j}}^{*}\bigl(\mathcal{H}_{j}^{\gamma_{j}}/((G^{(\mathfrak{X})}_{\alpha}\mathscr{F})^{(\gamma_{j})})\bigr)$$

is a (locally) $\kappa$-presentable quasi-coherent sheaf on $X_{\gamma}$. In particular, the latter quasi-coherent quotient sheaf is $\kappa$-generated as an object of $X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}$.

By Lemma 5.12(a), it follows that there exists a $\kappa$-generated quasi-coherent subsheaf $\mathcal{K}\subset i_{\gamma,\gamma_{j}}^{*}\mathcal{H}_{j}^{\gamma_{j}}$ such that $i_{\gamma,\gamma_{j}}^{*}\mathcal{H}_{j}^{\gamma_{j}}=(G^{(\mathfrak{X})}_{\alpha}\mathscr{F})^{(\gamma)}+\mathcal{K}$. Applying statement (H4) of Theorem 5.1 to the $\kappa$-generated subobject $\mathcal{K}\subset\mathscr{F}^{(\gamma)}$, we obtain a subset $C\subset\lambda$,  $C\in L_{\gamma}$, with the cardinality of $C$ smaller than $\kappa$, such that $\mathcal{K}\subset\ell_{\gamma}(C)\subset\mathscr{F}^{(\gamma)}$.

Now we put $E_{k}^{\gamma}=E_{j}^{\gamma}\cup C$. Setting $\mathcal{H}_{k}^{\gamma}=\ell_{\gamma}(E_{k}^{\gamma})\subset\mathscr{F}^{(\gamma)}$, we have $i_{\gamma,\gamma_{j}}^{*}\mathcal{H}_{j}^{\gamma_{j}}\subset\mathcal{H}_{k}^{\gamma}$.

Case IV: $\gamma>\gamma_{j}$. So we have the transition morphism of schemes $i_{\gamma_{j},\gamma}\colon X_{\gamma_{j}}\longrightarrow X_{\gamma}$. Once again, we have $i^{*}_{\gamma_{j},\gamma}((G^{(\mathfrak{X})}_{\alpha}\mathscr{F})^{(\gamma)})=(G^{(\mathfrak{X})}_{\alpha}\mathscr{F})^{(\gamma_{j})}$, hence $i^{*}_{\gamma_{j},\gamma}(\mathscr{F}^{(\gamma)}/(G^{(\mathfrak{X})}_{\alpha}\mathscr{F})^{(\gamma)})=\mathscr{F}^{(\gamma_{j})}/(G^{(\mathfrak{X})}_{\alpha}\mathscr{F})^{(\gamma_{j})}$. The quasi-coherent sheaf $\mathcal{H}_{j}^{\gamma_{j}}/((G^{(\mathfrak{X})}_{\alpha}\mathscr{F})^{(\gamma_{j})})$ on $X_{\gamma_{j}}$ is (locally) $\kappa$-presentable, hence $\kappa$-generated as an object of $X_{\gamma_{j}}{\operatorname{\mathsf{--Qcoh}}}$.

By Lemma 5.12(b), it follows that there exists a $\kappa$-generated quasi-coherent subsheaf $\mathcal{K}\subset\mathscr{F}^{(\gamma)}$ for which the image of the induced morphism $i^{*}_{\gamma_{j},\gamma}\mathcal{K}\longrightarrow\mathscr{F}^{(\gamma_{j})}/((G^{(\mathfrak{X})}_{\alpha}\mathscr{F})^{(\gamma_{j})})$ in $X_{\gamma_{j}}{\operatorname{\mathsf{--Qcoh}}}$ contains $\mathcal{H}_{j}^{\gamma_{j}}/((G^{(\mathfrak{X})}_{\alpha}\mathscr{F})^{(\gamma_{j})})$. Once again, we apply statement (H4) of Theorem 5.1 to the $\kappa$-generated subobject $\mathcal{K}\subset\mathscr{F}^{(\gamma)}$ and obtain a subset $C\subset\lambda$,  $C\in L_{\gamma}$, with the cardinality of $C$ smaller than $\kappa$, such that $\mathcal{K}\subset\ell_{\gamma}(C)\subset\mathscr{F}^{(\gamma)}$.

Once again, we put $E_{k}^{\gamma}=E_{j}^{\gamma}\cup C$. Setting $\mathcal{H}_{k}^{\gamma}=\ell_{\gamma}(E_{k}^{\gamma})\subset\mathscr{F}^{(\gamma)}$, we have $\mathcal{H}_{j}^{\gamma_{j}}\subset i_{\gamma_{j},\gamma}^{*}\mathcal{H}_{k}^{\gamma}\subset\mathscr{F}^{(\gamma_{j})}$.

The construction of the subsets $E_{j}^{\gamma}\subset\lambda$,  $E_{j}^{\gamma}\in L_{\gamma}$, for all ordinals $0\leq j\leq\mu$ and all indices $\gamma\in\Gamma$, is finished. The cardinality of the complement $E_{j}^{\gamma}\setminus D_{\alpha}^{\gamma}$ always remains smaller than $\kappa$, since the union of at most $\mu$ sets of cardinality smaller than $\kappa$ has cardinality smaller than $\kappa$.

Now we put $\mathcal{F}^{\gamma}=\ell_{\gamma}(E_{\mu}^{\gamma})\subset\mathscr{F}^{(\gamma)}$ for all $\gamma\in\Gamma$. So we have $\mathcal{F}^{\gamma}=\varinjlim_{j<\mu}\mathcal{H}_{j}^{\gamma}$. Let us show that, for every pair of indices $\delta<\epsilon\in\Gamma$, we have $i^{*}_{\delta\epsilon}\mathcal{F}^{\epsilon}=\mathcal{F}^{\delta}\subset\mathscr{F}^{(\delta)}$.

Indeed, in order to prove the inclusion $i^{*}_{\delta\epsilon}\mathcal{F}^{\epsilon}\subset\mathcal{F}^{\delta}$, consider the cofinal set of ordinals $0\leq j<\mu$ for which $\psi(j)=\epsilon$. So we have $\gamma_{j}=\psi(j)=\epsilon$; put $k=j+1$ and $\gamma=\delta$. According to Case III above, we have $i_{\delta\epsilon}^{*}\mathcal{H}_{j}^{\epsilon}\subset\mathcal{H}_{k}^{\delta}$. Passing to the directed colimit over the ordinals $0\leq j<\mu$ with $\psi(j)=\epsilon$, we conclude that $i^{*}_{\delta\epsilon}\mathcal{F}^{\epsilon}\subset\mathcal{F}^{\delta}$.

In order to prove the converse inclusion $\mathcal{F}^{\delta}\subset i^{*}_{\delta\epsilon}\mathcal{F}^{\epsilon}$, consider the cofinal set of ordinals $0\leq j<\mu$ for which $\psi(j)=\delta$. So we have $\gamma_{j}=\psi(j)=\delta$; put $k=j+1$ and $\gamma=\epsilon$. According to Case IV above, we have $\mathcal{H}_{j}^{\delta}\subset i_{\delta\epsilon}^{*}\mathcal{H}_{k}^{\epsilon}$. Passing to the directed colimit over the ordinals $0\leq j<\mu$ with $\psi(j)=\delta$, we conclude that $\mathcal{F}^{\delta}\subset i^{*}_{\delta\epsilon}\mathcal{F}^{\epsilon}$.

It remains to put $D_{\beta}^{\gamma}=E_{\mu}^{\gamma}$ for all $\gamma\in\Gamma$. According to the argument above, the quasi-coherent subsheaves $\mathcal{F}^{\gamma}=\ell_{\gamma}(D_{\beta}^{\gamma})\subset\mathscr{F}^{(\gamma)}$, taken together for all indices $\gamma\in\Gamma$, form an admissible subobject $G^{(\mathfrak{X})}_{\beta}\mathscr{F}\subset\mathscr{F}$ in the exact category $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$. So we have $(G^{(\mathfrak{X})}_{\beta}\mathscr{F})^{(\gamma)}=\mathcal{F}^{\gamma}$ for all $\gamma\in\Gamma$.

The admissible quotient object $G^{(\mathfrak{X})}_{\beta}\mathscr{F}/G^{(\mathfrak{X})}_{\alpha}\mathscr{F}$ belongs to $\mathsf{S}_{\mathfrak{X}}$, since the cardinalities of the sets $D_{\beta}^{\gamma}\setminus D_{\alpha}^{\gamma}$ are smaller than $\kappa$ for all $\gamma\in\Gamma$. Finally, we have $\alpha\subset D_{\alpha}^{\gamma}\subset\lambda$ for all ordinals $0\leq\alpha\leq\lambda$ and indices $\gamma\in\Gamma$ by construction; so $D_{\lambda}^{\gamma}=\lambda$, hence $\ell_{\gamma}(D_{\lambda}^{\gamma})=\mathscr{F}^{(\gamma)}$ and $G^{(\mathfrak{X})}_{\lambda}\mathscr{F}=\mathscr{F}$. ∎

###### Corollary 5.14.

Let $\kappa\geq\aleph_{1}$ be an uncountable regular cardinal and $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}X_{\gamma}$ be an ind-scheme represented by a directed diagram of concentrated schemes indexed by a directed poset $\Gamma$ of cardinality smaller than $\kappa$. In this setting:

(a) Assume further that, for every index $\gamma\in\Gamma$ and every affine open subscheme $U\subset X_{\gamma}$, the cardinality of the ring $\mathcal{O}_{X_{\gamma}}(U)$ is smaller than $\kappa$. Then the exact category of flat pro-quasi-coherent pro-sheaves $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ is $\kappa$-deconstructible in itself (i. e., as a class of objects in $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$).

(b) The class of all very flat pro-quasi-coherent pro-sheaves $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{vfl}}$ is $\kappa$-deconstructible in the exact category $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$.

###### Proof.

Compare Corollary 5.9 with Theorem 5.13. ∎

### 5.5. Deconstructibility for complexes

The following theorem is the second main result of Section 5.

###### Theorem 5.15.

Let $\kappa\geq\aleph_{1}$ be an uncountable regular cardinal and $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}X_{\gamma}$ be an ind-scheme represented by a directed diagram of concentrated schemes indexed by a directed poset $\Gamma$ of cardinality smaller than $\kappa$. Suppose that we are given, for every index $\gamma\in\Gamma$, a class of complexes of flat quasi-coherent sheaves $\mathsf{F}_{\gamma}\subset\mathsf{Com}(X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})$ on $X_{\gamma}$ such that the class $\mathsf{F}_{\gamma}$ is $\kappa$-deconstructible in $\mathsf{Com}(X_{\gamma}{\operatorname{\mathsf{--Qcoh}}})$, or equivalently, in $\mathsf{Com}(X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})$. Denote by $\mathsf{F}_{\mathfrak{X}}\subset\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})$ the class of all complexes of flat pro-quasi-coherent pro-sheaves $\mathscr{F}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ on $\mathfrak{X}$ such that $\mathscr{F}^{{\text{\smaller\smaller\(\scriptstyle\bullet\)}}\,(\gamma)}\in\mathsf{F}_{\gamma}$ for every index $\gamma\in\Gamma$. Then the class $\mathsf{F}_{\mathfrak{X}}$ is $\kappa$-deconstructible in $\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})$.

###### Proof.

We refer to Theorem 4.12 for the underlying assertion that the category $\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})$ is $\kappa$-accessible, and for the description of the $\kappa$-presentable objects of $\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})$. The proof of the present theorem is completely similar to that of Theorem 5.13. One just needs to replace all the mentions of the Grothendieck categories $X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}$ with the Grothendieck categories $\mathsf{Com}(X_{\gamma}{\operatorname{\mathsf{--Qcoh}}})$, and all the mentions of the exact subcategories $X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}\subset X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}$ with the exact subcategories $\mathsf{Com}(X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}})\subset\mathsf{Com}(X_{\gamma}{\operatorname{\mathsf{--Qcoh}}})$. The Grothendieck category $\mathsf{Com}(X_{\gamma}{\operatorname{\mathsf{--Qcoh}}})$ is actually locally finitely presentable by Lemma 4.7 (since $X_{\gamma}$ is a concentrated scheme by assumption), hence also locally $\kappa$-presentable. ∎

###### Corollary 5.16.

Let $\kappa\geq\aleph_{1}$ be an uncountable regular cardinal and $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}X_{\gamma}$ be an ind-scheme represented by a directed diagram of concentrated schemes indexed by a directed poset $\Gamma$ of cardinality smaller than $\kappa$. In this setting:

(a) Assume further that, for every index $\gamma\in\Gamma$ and every affine open subscheme $U\subset X_{\gamma}$, the cardinality of the ring $\mathcal{O}_{X_{\gamma}}(U)$ is smaller than $\kappa$. Then the exact category of complexes of flat pro-quasi-coherent pro-sheaves $\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})$ is $\kappa$-deconstructible in itself, i. e., as a class of objects in $\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})$.

(b) The class of all complexes of very flat pro-quasi-coherent pro-sheaves $\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{vfl}})$ is $\kappa$-deconstructible in the exact category $\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})$.

###### Proof.

Compare Corollary 5.10 with Theorem 5.15. ∎

###### Corollary 5.17.

Let $\kappa\geq\aleph_{1}$ be an uncountable regular cardinal and $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}X_{\gamma}$ be an ind-scheme represented by a directed diagram of concentrated schemes indexed by a directed poset $\Gamma$ of cardinality smaller than $\kappa$. In this setting:

(a) Assume further that, for every index $\gamma\in\Gamma$ and every affine open subscheme $U\subset X_{\gamma}$, the cardinality of the ring $\mathcal{O}_{X_{\gamma}}(U)$ is smaller than $\kappa$. Then the class $\mathsf{Ac}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})\subset\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})$ of all acyclic complexes in the exact category $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ of flat pro-quasi-coherent pro-sheaves on $\mathfrak{X}$ is $\kappa$-deconstructible in the exact category $\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})$.

(b) The class $\mathsf{Ac}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{vfl}})\subset\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})$ of all acyclic complexes in the exact category $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{vfl}}$ of very flat pro-quasi-coherent pro-sheaves on $\mathfrak{X}$ is $\kappa$-deconstructible in the exact category $\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})$.

###### Proof.

Compare Corollary 5.11 with Theorem 5.15. ∎

## 6. The $\Ext^{1}$-Orthogonality Argument on Ind-Schemes

In this section we recall and generalize an argument from [41, Section 8.5] proving $\Ext^{1}$-orthogonality of some flat pro-quasi-coherent pro-sheaves $\mathscr{F}$ and $\mathscr{C}$ on a reasonable $\aleph_{0}$-ind-scheme $\mathfrak{X}$ under certain conditions on the inverse images of $\mathscr{F}$ and $\mathscr{C}$ to closed subschemes of $\mathfrak{X}$.

### 6.1. Background on the $\Ext$ notation

As a general rule, we denote the abelian groups of morphisms in an additive category $\mathsf{K}$ by $\Hom_{\mathsf{K}}({-},{-})$ and the Yoneda $\Ext$ groups in an exact category $\mathsf{E}$ by $\Ext^{*}_{\mathsf{E}}({-},{-})$.

Given a scheme $X$, we denote by $\Hom_{X}({-},{-})$ the abelian groups of morphisms in the abelian category of quasi-coherent sheaves $X{\operatorname{\mathsf{--Qcoh}}}$. Given an ind-scheme $\mathfrak{X}$, we denote by $\Hom_{(\mathfrak{X})}({-},{-})$ the abelian groups of morphisms in the exact category of flat pro-quasi-coherent pro-sheaves $X{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$.

Furthermore, we denote by $\Ext^{*}_{X}({-},{-})$ the $\Ext$ groups computed in the abelian category $X{\operatorname{\mathsf{--Qcoh}}}$. We denote by $\Ext^{*}_{(\mathfrak{X})}({-},{-})$ the $\Ext$ groups computed in the exact category $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$.

Notice that, generally speaking, there is *no reason* for the $\Ext$ groups computed in the exact category of flat quasi-coherent sheaves $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ to agree with the $\Ext$ groups in the abelian category $X{\operatorname{\mathsf{--Qcoh}}}$. However, the groups ($\Hom=\Ext^{0}$ and) $\Ext^{1}$ computed in $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ and in $X{\operatorname{\mathsf{--Qcoh}}}$ always agree, as $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ is a full subcategory closed under extensions in $X{\operatorname{\mathsf{--Qcoh}}}$.

The full subcategory $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ is also always closed under kernels of epimorphisms in $X{\operatorname{\mathsf{--Qcoh}}}$. On a quasi-compact semi-separated scheme $X$, any quasi-coherent sheaf is a quotient sheaf of a flat quasi-coherent sheaf [27, Section 2.4], [28, Section 3.2], [10, Lemma A.1], [29, Lemma 4.1.1 or 4.1.8]. It follows that all the groups $\Ext^{*}$ computed in $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ agree with the ones computed in $X{\operatorname{\mathsf{--Qcoh}}}$ in this case (see [23, Theorem 12.1(b)], [22, Proposition 13.2.2(i)], [29, Proposition A.2.1 or A.3.1(a)], or [40, Lemma 6.3]).

### 6.2. The general formulation of orthogonality

We start with restating a lemma from [41, Section 8.5].

###### Lemma 6.1.

Let $i\colon Z\longrightarrow X$ be a closed immersion of schemes, and let $\mathcal{I}\subset\mathcal{O}_{X}$ be the corresponding quasi-coherent sheaf of ideals on $X$. Then, for any flat quasi-coherent sheaf $\mathcal{F}$ on $X$, there is a natural short exact sequence of quasi-coherent sheaves on $X$

$$0\mskip 1.5mu\relbar\joinrel\relbar\joinrel\rightarrow\mskip 1.5mu\mathcal{I}\otimes_{\mathcal{O}_{X}}\mathcal{F}\mskip 1.5mu\relbar\joinrel\relbar\joinrel\rightarrow\mskip 1.5mu\mathcal{F}\mskip 1.5mu\relbar\joinrel\relbar\joinrel\rightarrow\mskip 1.5mui_{*}i^{*}\mathcal{F}\mskip 1.5mu\relbar\joinrel\relbar\joinrel\rightarrow\mskip 1.5mu0,$$

where $\mathcal{F}\longrightarrow i_{*}i^{*}\mathcal{F}$ is the adjunction unit for the pair of adjoint functors of inverse and direct image $i^{*}\colon X{\operatorname{\mathsf{--Qcoh}}}\longrightarrow Z{\operatorname{\mathsf{--Qcoh}}}$ and $i_{*}\colon Z{\operatorname{\mathsf{--Qcoh}}}\longrightarrow X{\operatorname{\mathsf{--Qcoh}}}$.

###### Proof.

This is [41, Lemma 8.5.5]. ∎

Recall the shorthand notation $\mathscr{G}^{(\gamma)}=\mathscr{G}^{(X_{\gamma})}\in X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ for a flat pro-quasi-coherent pro-sheaf $\mathscr{G}$ on an ind-scheme $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}X_{\gamma}$.

###### Theorem 6.2.

Let $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}X_{\gamma}$ be a strict $\aleph_{0}$-ind-scheme represented by a directed diagram of closed immersions of concentrated schemes indexed by the ordered set of positive integers $\Gamma=\mathbb{Z}_{\geq 1}$. Let $\mathscr{F}$ and $\mathscr{C}$ be flat pro-quasi-coherent pro-sheaves on $\mathfrak{X}$. Assume that

- (i) $\Ext^{1}_{X_{\gamma}}(\mathscr{F}^{(\gamma)},\mathscr{C}^{(\gamma)})=0$ for all $\gamma\in\mathbb{Z}_{\geq 1}$;

- (ii) $\Ext^{1}_{X_{\gamma}}(\mathscr{F}^{(\gamma)},\>\mathcal{I}_{\gamma}\otimes_{\mathcal{O}_{X_{\gamma}}}\mathscr{C}^{(\gamma)})=0$ for all $\gamma\in\mathbb{Z}_{\geq 2}$, where $\mathcal{I}_{\gamma}\subset\mathcal{O}_{X_{\gamma}}$ denotes the quasi-coherent sheaf of ideals of the closed subscheme $X_{\gamma-1}\subset X_{\gamma}$ for $\gamma\geq 2$.

Then $\Ext^{1}_{(\mathfrak{X})}(\mathscr{F},\mathscr{C})=0$.

###### Proof.

This is a generalization of [41, Lemma 8.5.7], and the proof is similar. Denote by $i_{\gamma}\colon X_{\gamma}\longrightarrow X_{\gamma+1}$,  $\gamma\in\mathbb{Z}_{\geq 1}$, the transition morphisms of schemes in the directed diagram $(X_{\gamma})_{\gamma\in\Gamma}$. We need to show that any (admissible) short exact sequence $0\longrightarrow\mathscr{C}\longrightarrow\mathscr{G}\longrightarrow\mathscr{F}\longrightarrow 0$ in $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ splits. Denote by $j\colon\mathscr{C}\longrightarrow\mathscr{G}$ the admissible monomorphism of flat pro-quasi-coherent pro-sheaves in our short exact sequence and by $j^{(\gamma)}\colon\mathscr{C}^{(\gamma)}\longrightarrow\mathscr{G}^{(\gamma)}$ its inverse images to $X_{\gamma}\subset\mathfrak{X}$.

For any index $\gamma\in\mathbb{Z}_{\geq 1}$, the short exact sequence $0\longrightarrow\mathscr{C}^{(\gamma)}\longrightarrow\mathscr{G}^{(\gamma)}\longrightarrow\mathscr{F}^{(\gamma)}\longrightarrow 0$ in $X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ splits by condition (i). So we have a splitting morphism $s_{\gamma}\colon\mathscr{F}^{(\gamma)}\longrightarrow\mathscr{G}^{(\gamma)}$ in $X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$. To prove the theorem, we need to show that the splitting morphisms $s_{\gamma}$ can be chosen in such a way that they are compatible as $\gamma$ varies, in the sense that $s_{\gamma}=i_{\gamma}^{*}(s_{\gamma+1})$ for all $\gamma\in\mathbb{Z}_{\geq 1}$.

Proceeding by induction on $\gamma$, we can assume that we have already chosen a splitting morphism $s_{\gamma}$, and we need to find a splitting morphism $s_{\gamma+1}$ satisfying the equation $s_{\gamma}=i_{\gamma}^{*}(s_{\gamma+1})$. Pick an arbitrary splitting morphism $s^{\prime}_{\gamma+1}\colon\mathscr{F}^{(\gamma+1)}\longrightarrow\mathscr{G}^{(\gamma+1)}$ for the split short exact sequence $0\longrightarrow\mathscr{C}^{(\gamma+1)}\longrightarrow\mathscr{G}^{(\gamma+1)}\longrightarrow\mathscr{F}^{(\gamma+1)}\longrightarrow 0$ in $X_{\gamma+1}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$. Then the difference $s_{\gamma}-i_{\gamma}^{*}(s^{\prime}_{\gamma+1})\colon\mathscr{F}^{(\gamma)}\longrightarrow\mathscr{G}^{(\gamma)}$ factorizes through the admissible monomorphism $\mathscr{C}^{(\gamma)}\longrightarrow\mathscr{G}^{(\gamma)}$, so we obtain a morphism $t_{\gamma}\colon\mathscr{F}^{(\gamma)}\longrightarrow\mathscr{C}^{(\gamma)}$ in $X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$. Specifically, we have $s_{\gamma}-i_{\gamma}^{*}(s^{\prime}_{\gamma+1})=j^{(\gamma)}\circ t_{\gamma}$.

All we need to do is to lift the morphism $t_{\gamma}$ to $X_{\gamma+1}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$, i. e., find a morphism $t_{\gamma+1}\colon\mathscr{F}^{(\gamma+1)}\longrightarrow\mathscr{C}^{(\gamma+1)}$ such that $t_{\gamma}=i_{\gamma}^{*}(t_{\gamma+1})$. After this is done, the desired splitting morphism $s_{\gamma+1}\colon\mathscr{F}^{(\gamma+1)}\longrightarrow\mathscr{G}^{(\gamma+1)}$ compatible with $s_{\gamma}$ will be constructed as the sum ot two morphisms $s_{\gamma+1}=s^{\prime}_{\gamma+1}+j^{(\gamma+1)}\circ t_{\gamma+1}$.

The morphism $t_{\gamma}\colon i_{\gamma}^{*}\mathscr{F}^{(\gamma+1)}\longrightarrow i_{\gamma}^{*}\mathscr{C}^{(\gamma+1)}$ in $X_{\gamma}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ corresponds by adjunction to a morphism $\tilde{t}_{\gamma}\colon\mathscr{F}^{(\gamma+1)}\longrightarrow i_{\gamma}{}_{*}i_{\gamma}^{*}\mathscr{C}^{(\gamma+1)}$ in $X_{\gamma+1}{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$. Lifing $t_{\gamma}$ to a morphism $t_{\gamma+1}\colon\mathscr{F}^{(\gamma+1)}\longrightarrow\mathscr{C}^{(\gamma+1)}$ such that $t_{\gamma}=i_{\gamma}^{*}(t_{\gamma+1})$ is equivalent to lifting $\tilde{t}_{\gamma}$ to a morphism $t_{\gamma+1}\colon\mathscr{F}^{(\gamma+1)}\longrightarrow\mathscr{C}^{(\gamma+1)}$ such that the composition of $t_{\gamma+1}$ with the adjunction morphism $\mathscr{C}^{(\gamma+1)}\longrightarrow i_{\gamma}{}_{*}i_{\gamma}^{*}\mathscr{C}^{(\gamma+1)}$ is equal to $\tilde{t}_{\gamma}$.

Finally, by Lemma 6.1 we have a short exact sequence $0\longrightarrow\mathcal{I}_{\gamma+1}\otimes_{\mathcal{O}_{X_{\gamma+1}}}\mathscr{C}^{(\gamma+1)}\longrightarrow\mathscr{C}^{(\gamma+1)}\longrightarrow i_{\gamma}{}_{*}i_{\gamma}^{*}\mathscr{C}^{(\gamma+1)}\longrightarrow 0$ in $X_{\gamma+1}{\operatorname{\mathsf{--Qcoh}}}$. By condition (ii), the group $\Ext^{1}_{X_{\gamma+1}}(\mathscr{F}^{(\gamma+1)},\>\mathcal{I}_{\gamma+1}\otimes_{\mathcal{O}_{X_{\gamma+1}}}\mathscr{C}^{(\gamma+1)})$ vanishes. Hence any morphism $\mathscr{F}^{(\gamma+1)}\longrightarrow i_{\gamma}{}_{*}i_{\gamma}^{*}\mathscr{C}^{(\gamma+1)}$ in the abelian category $X_{\gamma+1}{\operatorname{\mathsf{--Qcoh}}}$ can be lifted to a morphism $\mathscr{F}^{(\gamma+1)}\longrightarrow\mathscr{C}^{(\gamma+1)}$, and we are done. ∎

### 6.3. Background on contraadjusted and cotorsion quasi-coherent sheaves

This section is an extraction from [29, Section 4.1].

Let $X$ be a scheme. A quasi-coherent sheaf $\mathcal{C}$ on $X$ is said to be *cotorsion* [13] if $\Ext^{1}_{X}(\mathcal{F},\mathcal{C})=0$ for all flat quasi-coherent sheaves $\mathcal{F}$ on $X$. Similarly, a quasi-coherent sheaf $\mathcal{C}$ on $X$ is said to be *contraadjusted* [29, Sections 2.5 and 4.1] if $\Ext^{1}_{X}(\mathcal{F},\mathcal{C})=0$ for all very flat quasi-coherent sheaves $\mathcal{F}$ on $X$.

In particular, a quasi-coherent sheaf $\mathcal{C}$ on an affine scheme $U$ is cotorsion if and only if the $\mathcal{O}(U)$-module $\mathcal{C}(U)$ is cotorsion. A quasi-coherent sheaf $\mathcal{C}$ on $U$ is contraadjusted if and only if the $\mathcal{O}(U)$-module $\mathcal{C}(U)$ is contraadjusted. (See Section 3.3 for the module-theoretic background.)

The classes of contraadjusted and cotorsion quasi-coherent sheaves on any scheme $X$ are obviously closed under extensions and direct summands. Both the classes are preserved by the direct images with respect to quasi-compact quasi-separated morphisms of schemes [29, Section 2.5]. We denote the full subcategories of cotorsion and contraadjusted quasi-coherent sheaves by $X{\operatorname{\mathsf{--Qcoh}}}^{\mathsf{cot}}\subset X{\operatorname{\mathsf{--Qcoh}}}^{\mathsf{cta}}\subset X{\operatorname{\mathsf{--Qcoh}}}$.

A more substantial theory of contraadjusted and cotorsion quasi-coherent sheaves can be developed for quasi-compact semi-separated schemes $X$  [29, Section 4.1]. The key fact is that, on such a scheme $X$, any quasi-coherent sheaf $\mathcal{M}$ is a quotient sheaf of a flat quasi-coherent sheaf $\mathcal{F}$  [27, Section 2.4], [28, Section 3.2]. Actually, one can even choose $\mathcal{F}$ to be a very flat quasi-coherent sheaf [29, Lemma 4.1.1]. The explicit construction of such a flat/very flat quasi-coherent sheaf $\mathcal{F}$ for a given quasi-coherent sheaf $\mathcal{M}$ suggested in [10, Lemma A.1] and further developed in [29, Lemmas 4.1.1 and 4.1.8] plays a crucial role.

###### Proposition 6.3.

Let $X$ be a quasi-compact semi-separated scheme and $\mathcal{M}$ be a quasi-coherent sheaf on $X$. Then

(a) there exists a short exact sequence $0\longrightarrow\mathcal{C}\longrightarrow\mathcal{F}\longrightarrow\mathcal{M}\longrightarrow 0$ in $X{\operatorname{\mathsf{--Qcoh}}}$ with a flat quasi-coherent sheaf $\mathcal{F}$ and a cotorsion quasi-coherent sheaf $\mathcal{C}$;

(b) there exists a short exact sequence $0\longrightarrow\mathcal{M}\longrightarrow\mathcal{C}\longrightarrow\mathcal{F}\longrightarrow 0$ in $X{\operatorname{\mathsf{--Qcoh}}}$ with a cotorsion quasi-coherent sheaf $\mathcal{C}$ and a flat quasi-coherent sheaf $\mathcal{F}$.

###### Proof.

Part (b) is “almost” a special case of [13, Corollary 4.2] in view of the *Wakamatsu lemma* [55, Lemma 2.1.2]. The facts that every object of the Grothendieck category $X{\operatorname{\mathsf{--Qcoh}}}$ is a subobject of an injective object, and any injective quasi-coherent sheaf is cotorsion, implying that any cotorsion (pre)envelope is a monomorphism, are used here. With this approach, one also needs to use the fact that the vanishing of $\Ext^{1}_{X}(\mathcal{F},\mathcal{C})$ for all cotorsion quasi-coherent sheaves $\mathcal{C}$ implies flatness of a quasi-coherent sheaf $\mathcal{F}$. The latter fact is provable for quasi-compact semi-separated schemes $X$ using existence of a flat generator in $X{\operatorname{\mathsf{--Qcoh}}}$.

Part (a) follows from part (b) and the above-mentioned result from [27, Section 2.4], [28, Section 3.2], or [10, Lemma A.1] by virtue of the *Salce lemma* [47], [29, Lemma B.1.1(a)].

Alternatively, our preferred proof can be found in [29, Section 4.1]; see [29, Corollary 4.1.11(a–b)]. ∎

###### Proposition 6.4.

Let $X$ be a quasi-compact semi-separated scheme and $\mathcal{M}$ be a quasi-coherent sheaf on $X$. Then

(a) there exists a short exact sequence $0\longrightarrow\mathcal{C}\longrightarrow\mathcal{F}\longrightarrow\mathcal{M}\longrightarrow 0$ in $X{\operatorname{\mathsf{--Qcoh}}}$ with a very flat quasi-coherent sheaf $\mathcal{F}$ and a contraadjusted quasi-coherent sheaf $\mathcal{C}$;

(b) there exists a short exact sequence $0\longrightarrow\mathcal{M}\longrightarrow\mathcal{C}\longrightarrow\mathcal{F}\longrightarrow 0$ in $X{\operatorname{\mathsf{--Qcoh}}}$ with a contraadjusted quasi-coherent sheaf $\mathcal{C}$ and a very flat quasi-coherent sheaf $\mathcal{F}$.

###### Proof.

This is [29, Corollary 4.1.4(a–b)]. ∎

###### Corollary 6.5.

Let $X$ be a quasi-compact semi-separated scheme.

(a) Let $\mathcal{F}$ be a flat quasi-coherent sheaf on $X$ and $\mathcal{C}$ be a cotorsion quasi-coherent sheaf on $X$. Then $\Ext_{X}^{n}(\mathcal{F},\mathcal{C})=0$ for all $n\geq 1$.

(b) The full subcategory $X{\operatorname{\mathsf{--Qcoh}}}^{\mathsf{cot}}$ of cotorsion quasi-coherent sheaves is closed under cokernels of monomorphisms in $X{\operatorname{\mathsf{--Qcoh}}}$.

###### Proof.

This is [29, Corollary 4.1.9] or [41, Corollary 7.5.6]. The assertions follow from the facts that any quasi-coherent sheaf on $X$ is a quotient sheaf of a flat quasi-coherent sheaf and the class of flat quasi-coherent sheaves is closed under kernels of epimorphisms in $X{\operatorname{\mathsf{--Qcoh}}}$. ∎

###### Corollary 6.6.

Let $X$ be a quasi-compact semi-separated scheme.

(a) Let $\mathcal{F}$ be a very flat quasi-coherent sheaf on $X$ and $\mathcal{C}$ be a contraadjusted quasi-coherent sheaf on $X$. Then $\Ext_{X}^{n}(\mathcal{F},\mathcal{C})=0$ for all $n\geq 1$.

(b) The full subcategory $X{\operatorname{\mathsf{--Qcoh}}}^{\mathsf{cta}}$ of contraadjusted quasi-coherent sheaves is closed under cokernels of monomorphisms in $X{\operatorname{\mathsf{--Qcoh}}}$.

###### Proof.

This is [29, Corollary 4.1.2] or [41, Corollary 7.5.3]. The assertions follow from the facts that any quasi-coherent sheaf on $X$ is a quotient sheaf of a very flat quasi-coherent sheaf (a weak form of Proposition 6.4(a)) and the class of very flat quasi-coherent sheaves is closed under kernels of epimorphisms in $X{\operatorname{\mathsf{--Qcoh}}}$. ∎

The following two propositions spell out *antilocality* properties of various classes of quasi-coherent sheaves, in the sense similar to [34, Section 4].

###### Proposition 6.7.

Let $X$ be a quasi-compact semi-separated scheme with a finite affine open covering $X=\bigcup_{\alpha=1}^{N}U_{\alpha}$. In this context:

(a) a quasi-coherent sheaf $\mathcal{C}$ on $X$ is cotorsion if and only if $\mathcal{C}$ is a direct summand of a finitely iterated extension of the direct images of cotorsion quasi-coherent sheaves from $U_{\alpha}$;

(b) a quasi-coherent sheaf $\mathcal{C}$ on $X$ is contraadjusted if and only if $\mathcal{C}$ is a direct summand of a finitely iterated extension of the direct images of contraadjusted quasi-coherent sheaves from $U_{\alpha}$.

###### Proof.

Part (a) is [29, Corollary 4.1.11(c)]. Part (b) is [29, Corollary 4.1.4(c)]. ∎

###### Proposition 6.8.

Let $X$ be a quasi-compact semi-separated scheme with a finite affine open covering $X=\bigcup_{\alpha=1}^{N}U_{\alpha}$. In this context:

(a) a quasi-coherent sheaf $\mathcal{C}$ on $X$ is flat and cotorsion if and only if $\mathcal{C}$ is a direct summand of a finite direct sum of the direct images of flat cotorsion quasi-coherent sheaves from $U_{\alpha}$;

(b) a quasi-coherent sheaf $\mathcal{C}$ on $X$ is flat and contraadjusted if and only if $\mathcal{C}$ is a direct summand of a finitely iterated extension of the direct images of flat contraadjusted quasi-coherent sheaves from $U_{\alpha}$;

(c) a quasi-coherent sheaf $\mathcal{C}$ on $X$ is very flat and contraadjusted if and only if $\mathcal{C}$ is a direct summand of a finite direct sum the direct images of very flat contraadjusted quasi-coherent sheaves from $U_{\alpha}$.

###### Proof.

Part (a) is [29, Lemma 4.1.12]. Part (b) is [29, Lemma 4.1.6]. Part (c) is [29, Lemma 4.1.5]. ∎

### 6.4. Pro-sheaves with flat contraadjusted and flat cotorsion components

We start with two lemmas essentially from [41, Section 8.5].

###### Lemma 6.9.

Let $i\colon Z\longrightarrow X$ be a closed immersion of quasi-compact semi-separated schemes and $i^{*}\colon X{\operatorname{\mathsf{--Qcoh}}}\longrightarrow Z{\operatorname{\mathsf{--Qcoh}}}$ be the inverse image functor. In this context:

(a) the functor $i^{*}$ takes flat contraadjusted quasi-coherent sheaves on $X$ to flat contraadjusted quasi-coherent sheaves on $Z$;

(b) if the schemes $X$ and $Z$ are Noetherian, then the functor $i^{*}$ takes flat cotorsion quasi-coherent sheaves on $X$ to flat cotorsion quasi-coherent sheaves on $Z$.

###### Proof.

Part (a) is [41, Corollary 8.5.4(a)]. Part (b) is a particular case of [41, Corollary 8.5.4(b)]. The arguments are based on the results of Proposition 6.8(a–b) above and [29, Lemmas 1.7.7(b) and 1.7.9(a)]. ∎

The definition of a (*locally*) *finitely generated* quasi-coherent sheaf on a concentrated scheme was given in Section 2.7.

###### Lemma 6.10.

Let $X$ be a quasi-compact semi-separated scheme and $\mathcal{M}$ be a locally finitely generated quasi-coherent sheaf on $X$. In this context:

(a) for any flat contraadjusted quasi-coherent sheaf $\mathcal{C}$ on $X$, the quasi-coherent sheaf $\mathcal{M}\otimes_{\mathcal{O}_{X}}\mathcal{C}$ on $X$ is contraadjusted;

(b) if the scheme $X$ is Noetherian then, for any flat cotorsion quasi-coherent sheaf $\mathcal{C}$ on $X$, the quasi-coherent sheaf $\mathcal{M}\otimes_{\mathcal{O}_{X}}\mathcal{C}$ on $X$ is cotorsion.

###### Proof.

Part (b) is [41, Corollary 8.5.3(b)]. Part (a) is a straightforward generalization of [41, Corollary 8.5.3(a)], provable in the same way. The arguments are based on the results of Proposition 6.8(a–b) above and [29, Corollaries 1.7.4(a) and 1.7.5(a)]. ∎

Let $\mathfrak{X}$ be a (strict ind-quasi-compact) ind-semi-separated ind-scheme. We will say that a flat pro-quasi-coherent pro-sheaf $\mathscr{C}$ on $\mathfrak{X}$ is *levelwise contraadjusted* if the flat quasi-coherent sheaf $\mathscr{C}^{(Z)}$ on $Z$ is contraadjusted for every closed subscheme $Z\subset\mathfrak{X}$.

Given a directed diagram of closed immersions of quasi-compact semi-separated schemes $(X_{\gamma})_{\gamma\in\Gamma}$ representing $\mathfrak{X}$, it suffices to check the contraadjustedness condition from the previous paragraph for the closed subschemes $Z=X_{\gamma}\subset\mathfrak{X}$,  $\gamma\in\Gamma$. This follows from Lemma 6.9(a).

Let $\mathfrak{X}$ be a (strict) ind-semi-separated ind-Noetherian ind-scheme. We will say that a flat pro-quasi-coherent pro-sheaf $\mathscr{C}$ on $\mathfrak{X}$ is *levelwise cotorsion* if the flat quasi-coherent sheaf $\mathscr{C}^{(Z)}$ on $Z$ is cotorsion for every closed subscheme $Z\subset\mathfrak{X}$.

Given a directed diagram of closed immersions of semi-separated Noetherian schemes $(X_{\gamma})_{\gamma\in\Gamma}$ representing $\mathfrak{X}$, it suffices to check the cotorsion condition from the previous paragraph for the closed subschemes $Z=X_{\gamma}\subset\mathfrak{X}$,  $\gamma\in\Gamma$. This follows from Lemma 6.9(b).

The definition of a *reasonable closed immersion* of concentrated schemes, as well as that of a *reasonable ind-scheme*, was given in Section 2.7.

###### Corollary 6.11.

(a) Let $\mathfrak{X}$ be a (strict ind-quasi-compact) ind-semi-separated reasonable $\aleph_{0}$-ind-scheme. Then one has $\Ext_{(\mathfrak{X})}^{1}(\mathscr{F},\mathscr{C})=0$ for any very flat pro-quasi-coherent pro-sheaf $\mathscr{F}$ and any levelwise contraadjusted flat pro-quasi-coherent pro-sheaf $\mathscr{C}$ on $\mathfrak{X}$. In particular, any levelwise contraadjusted very flat pro-quasi-coherent pro-sheaf on $\mathfrak{X}$ is an injective object of the exact category $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{vfl}}$.

(b) Let $\mathfrak{X}$ be a (strict) ind-semi-separated ind-Noetherian $\aleph_{0}$-ind-scheme. Then one has $\Ext_{(\mathfrak{X})}^{1}(\mathscr{F},\mathscr{C})=0$ for any flat pro-quasi-coherent pro-sheaf $\mathscr{F}$ and any levelwise cotorsion flat pro-quasi-coherent pro-sheaf $\mathscr{C}$ on $\mathfrak{X}$. In other words, any levelwise cotorsion flat pro-quasi-coherent pro-sheaf on $\mathfrak{X}$ is an injective object of the exact category $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$.

###### Proof.

This is a generalization of [41, Lemma 8.5.7] from (adic Noetherian) formal schemes to ind-schemes. This is also a far-reaching partial generalization of the contramodule-theoretic $\Ext^{1}$-orthogonality results of [29, Lemma E.4.3 and Corollary E.5.2]; cf. Examples 3.1 and 3.2 above.

Part (a): by Corollary 2.3(b) and the subsequent paragraph, together with Lemma 2.4(b), the ind-scheme $\mathfrak{X}$ can be represented by a countable directed diagram of reasonable closed immersions of quasi-compact semi-separated schemes. Now the assertion follows from Theorem 6.2, which is applicable in view of Lemma 6.10(a).

Part (b): by Corollary 2.3(b–c) and the subsequent paragraph, together with Lemma 2.4(b), the ind-scheme $\mathfrak{X}$ can be represented by a countable directed diagram of closed immersions of semi-separated Noetherian schemes. Now the assertion follows from Theorem 6.2, which is applicable in view of Lemma 6.10(b). ∎

### 6.5. Orthogonality for complexes

The following theorem is a straightforward extension of Theorem 6.2 from (flat pro-quasi-coherent) pro-sheaves to complexes of pro-sheaves. The termwise exact structure on complexes, as defined at the end of Section 5.2, is presumed in the $\Ext$ notation here and below.

###### Theorem 6.12.

Let $\mathfrak{X}=\mathop{\text{``\(\varinjlim\)''\!\!}}\nolimits_{\gamma\in\Gamma}X_{\gamma}$ be a strict $\aleph_{0}$-ind-scheme represented by a directed diagram of closed immersions of concentrated schemes indexed by the ordered set of positive integers $\Gamma=\mathbb{Z}_{\geq 1}$. Let $\mathscr{F}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ and $\mathscr{C}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ be two complexes of flat pro-quasi-coherent pro-sheaves on $\mathfrak{X}$. Assume that

- (i) $\Ext^{1}_{\mathsf{Com}(X_{\gamma}{\operatorname{\mathsf{--Qcoh}}})}(\mathscr{F}^{{\text{\smaller\smaller\(\scriptstyle\bullet\)}}\,(\gamma)},\mathscr{C}^{{\text{\smaller\smaller\(\scriptstyle\bullet\)}}\,(\gamma)})=0$ for all $\gamma\in\mathbb{Z}_{\geq 1}$;

- (ii) $\Ext^{1}_{\mathsf{Com}(X_{\gamma}{\operatorname{\mathsf{--Qcoh}}})}(\mathscr{F}^{{\text{\smaller\smaller\(\scriptstyle\bullet\)}}\,(\gamma)},\>\mathcal{I}_{\gamma}\otimes_{\mathcal{O}_{X_{\gamma}}}\mathscr{C}^{{\text{\smaller\smaller\(\scriptstyle\bullet\)}}\,(\gamma)})=0$ for all $\gamma\in\mathbb{Z}_{\geq 2}$, where $\mathcal{I}_{\gamma}\subset\mathcal{O}_{X_{\gamma}}$ denotes the quasi-coherent sheaf of ideals of the closed subscheme $X_{\gamma-1}\subset X_{\gamma}$.

Then $\Ext^{1}_{\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})}(\mathscr{F}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}},\mathscr{C}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}})=0$.

###### Proof.

The same argument as in the proof of Theorem 6.2 applies. One just needs to work with complexes of pro-sheaves and sheaves (short exact sequences of complexes, morphisms of complexes etc.) throughout, instead of single pro-sheaves and sheaves. ∎

We need another bit of recollection of known material.

###### Proposition 6.13.

Let $X$ be a quasi-compact semi-separated scheme. Then

(a) for any acyclic complex $\mathcal{F}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ in the exact category of very flat quasi-coherent sheaves $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ and any complex of contraadjusted quasi-coherent sheaves $\mathcal{C}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ on $X$, one has $\Ext^{1}_{\mathsf{Com}(X{\operatorname{\mathsf{--Qcoh}}})}(\mathcal{F}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}},\mathcal{C}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}})=0$;

(b) for any acyclic complex $\mathcal{F}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ in the exact category of flat quasi-coherent sheaves $X{\operatorname{\mathsf{--Qcoh}}}_{\mathsf{fl}}$ and any complex of cotorsion quasi-coherent sheaves $\mathcal{C}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ on $X$, one has $\Ext^{1}_{\mathsf{Com}(X{\operatorname{\mathsf{--Qcoh}}})}(\mathcal{F}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}},\mathcal{C}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}})=0$.

###### Proof.

Part (b) is a scheme generalization of the theorem of Bazzoni, Cortés-Izurdiaga, and Estrada [4, Theorem 5.3]. The formulation can be found in [9, Theorem 3.3]. (Notice that the first paragraph of the proof of [9, Lemma 3.2] is erroneous, though the formulation of the lemma is true; this mistake in the proof in [9] was later corrected in [14, Theorem 6.3(2)], see also [14, Remark 6.7].) See [17, Lemma 2.1] or [29, Lemma B.1.7] for a background exact category-theoretic lemma about extensions of complexes.

Another reference is [29, Lemma 5.1.1(b)]. For a more general point of view, see [40, Proposition 2.1, Theorem 3.3 (2) $\Leftrightarrow$ (4), and Example 8.9].

Part (a) is an easier version of part (b). A direct reference is [29, Lemma 5.1.1(a)]. For a more general point of view, see [40, Proposition 2.1, Theorem 3.3 (2) $\Leftrightarrow$ (4), Corollary 6.5, Lemma 6.7, and Example 6.12(1)]. ∎

###### Corollary 6.14.

(a) Let $\mathfrak{X}$ be an ind-semi-separated reasonable $\aleph_{0}$-ind-scheme. Then one has $\Ext_{\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})}^{1}(\mathscr{F}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}},\mathscr{C}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}})=0$ for any acyclic complex $\mathscr{F}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ in the exact category of very flat pro-quasi-coherent pro-sheaves $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{vfl}}$ and any complex of levelwise contraadjusted flat pro-quasi-coherent pro-sheaves $\mathscr{C}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ on $\mathfrak{X}$.

(b) Let $\mathfrak{X}$ be an ind-semi-separated ind-Noetherian $\aleph_{0}$-ind-scheme. Then one has $\Ext_{\mathsf{Com}(\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}})}^{1}(\mathscr{F}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}},\mathscr{C}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}})=0$ for any acyclic complex $\mathscr{F}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ in the exact category of flat pro-quasi-coherent pro-sheaves $\mathfrak{X}{\operatorname{\mathsf{--Proqc}}}_{\mathsf{fl}}$ and any complex of levelwise cotorsion flat pro-quasi-coherent pro-sheaves $\mathscr{C}^{\text{\smaller\smaller\(\scriptstyle\bullet\)}}$ on $\mathfrak{X}$.

###### Proof.

The proof is similar to that of Corollary 6.11. The argument is based on Theorem 6.12, Lemma 6.10, and Proposition 6.13. ∎
