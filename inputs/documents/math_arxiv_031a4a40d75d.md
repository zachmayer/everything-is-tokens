---
url: https://arxiv.org/abs/2611.16226v1
published: 2026-11-12T03:20:33+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# On subgroup regular sets in generalized Cayley graphs

A subset $D$ of the vertex set of a graph is called an $(a,b)$-regular set if each vertex in $D$ has exactly $a$ neighbors in $D$, and each vertex outside $D$ has exactly $b$ neighbors in $D$. A proper subgroup $H$ of $G$ is called an $(a,b)$-regular set of $(G,\alpha)$ if it is an $(a,b)$-regular set of $GC(G,S,\alpha)$ for some generalized Cayley subset $S$ of $G$ induced by the involutory automorphism $\alpha$. This paper investigates subgroup $(0,b)$-regular sets in generalized Cayley graphs. We first obtain some necessary and sufficient conditions for a proper subgroup of a group $G$ to be a $(0,b)$-regular set of a generalized Cayley graph. In particular, we show that a proper normal subgroup $H$ of $G$ is a $(0,b)$-regular set of $(G,\alpha)$ if and only if $H$ is a perfect code of $(G,\alpha)$ for some odd integer $b,$ which generalizes the result in [F.S. Seiedali, Z. Akhlaghi, B. Khosravi. Generalized Cayley graphs and perfect code. Discrete Math. 2026]. Furthermore, for connected generalized Cayley graphs with $\alpha$-normal generalized Cayley subsets, we characterize subgroup $(0,b)$-regular sets via equitable partitions.

## 1 Introduction

All groups considered in this paper are finite, and all graphs are finite and simple. Let $\Gamma$ be a graph with vertex set $V(\Gamma)$ and edge set $E(\Gamma)$. For a vertex $v\in V(\Gamma)$, denote its neighbourhood by $N_{\Gamma}(v)$. For a subset $X\subseteq V(\Gamma)$, the induced subgraph on $X$ is written as $\Gamma[X]$. Let $a$ and $b$ be nonnegative integers. A nonempty proper subset $D\subseteq V(\Gamma)$ is called an $(a,b)$-regular set if every vertex in $D$ has exactly $a$ neighbours in $D$ and every vertex in $V(\Gamma)\setminus D$ has exactly $b$ neighbours in $D$. This notion unifies several classical concepts. $(0,1)$-regular sets correspond to perfect codes, and $(1,1)$-regular sets correspond to total perfect codes. Perfect codes and total perfect codes have been extensively studied in Cayley graphs [3, 4], Cayley sum graphs [9, 16, 1] and proper intersection power graphs [10]. More generally, regular sets in these graph classes have attracted considerable attention in recent years, see [6, 13, 14, 15, 17].

Generalized Cayley graphs, as a generalization of Cayley graphs, were introduced by Marušič, Scapellato and Zagaglia Salvi [11].

###### Definition 1.1.

Let $G$ be a group, $S\subseteq G$ and $\alpha\in\mathrm{Aut}(G)$ satisfy the following conditions

- (a) $\alpha^{2}=\mathrm{id}$, where $\mathrm{id}$ is the identity of $\mathrm{Aut}(G)$,

- (b) for any $g\in G$, $\alpha(g^{-1})g\notin S$,

- (c) for $g,h\in G$, if $\alpha(h^{-1})g\in S$, then $\alpha(g^{-1})h\in S$.

Then the graph with vertex set $G$ and edge set $\{\{g,h\}\mid\alpha(g^{-1})h\in S\}$ is called a generalized Cayley graph and denoted by $GC(G,S,\alpha)$. Here, $S$ is referred to as a generalized Cayley subset of $G$ induced by $\alpha$, and $GC(G,S,\alpha)$ is the generalized Cayley graph with respect to the pair $(S,\alpha)$. In particular, if $\alpha=\mathrm{id}$, then $GC(G,S,\alpha)$ is the Cayley graph $Cay(G,S)$.

If a proper subgroup $H$ of a group $G$ is an $(a,b)$-regular set of $GC(G,S,\alpha)$, then $H$ is called a subgroup $(a,b)$-regular set of $GC(G,S,\alpha)$. A proper subgroup $H$ of $G$ is called an $(a,b)$-regular set of $(G,\alpha)$ if it is an $(a,b)$-regular set of $GC(G,S,\alpha)$ for some generalized Cayley subset $S$ of $G$ induced by the involutory automorphism $\alpha$. In recent years, generalized Cayley graphs have attracted increasing attention. Their structural properties, including the isomorphism problem and connectivity, were studied in [5, 18]. In [7], Liao et al. established some necessary and sufficient conditions for a subset of a group to be a perfect code or a total perfect code in generalized Cayley graphs. Seiedali et al. [12] also determined all integer pairs $(a,b)$ for which a subgroup $H$ of an abelian group $G$ is an $(a,b)$-regular set in generalized Cayley graphs of $G$. These results indicate that classical notions in Cayley graphs and Cayley sum graphs, such as perfect codes and regular sets, admit natural extensions to generalized Cayley graphs.

The paper is organized as follows. In Section 2, we present some notations and useful lemmas. In Section 3, we obtain conditions under which a proper subgroup of a group is a $(0,b)$-regular set of a generalized Cayley graph. In Section 4, for connected generalized Cayley graphs with $\alpha$-normal generalized Cayley subsets, we further characterize, via equitable partitions, when a proper subgroup is a $(0,b)$-regular set.

## 2 Preliminaries

Let $G$ be a group with identity element $e$, and let $\alpha$ be an involutory automorphism of $G$. Define $\omega_{\alpha}(G)=\{\alpha(g^{-1})g\mid g\in G\}$, $\Omega_{\alpha}(G)=\{g\in G\setminus\omega_{\alpha}(G)\mid\alpha(g)=g^{-1}\}$ and $\mho_{\alpha}(G)=\{g\in G\mid\alpha(g)\neq g^{-1}\}$. Set $T_{\alpha}(G)=\omega_{\alpha}(G)\cup\Omega_{\alpha}(G)$. It is straightforward to check that $\alpha(x)=x^{-1}$ for every $x\in T_{\alpha}(G)$. Moreover, the sets $\omega_{\alpha}(G)$, $\Omega_{\alpha}(G)$ and $\mho_{\alpha}(G)$ form a partition of $G$. By Definition 1.1, a subset $S$ of $G$ is a generalized Cayley subset induced by $\alpha$ if and only if it satisfies $S\cap\omega_{\alpha}(G)=\emptyset$ and $\alpha(S)=S^{-1}$. A generalized Cayley subset $S$ of $G$ induced by $\alpha$ is called $\alpha$-normal if $\alpha(g^{-1})Sg=S$ holds for all $g\in G$. For $x\in G$ and a proper normal subgroup $H$ of $G$, define $\mathcal{L}_{x}=|Hx-\omega_{\alpha}(G)|$ and $\mathcal{L}(H)=\min\{\mathcal{L}_{x}\mid x\in G\setminus H\}$.

Throughout this section, $\alpha$ is an involutory automorphism of $G$, and $S$ is a generalized Cayley subset induced by $\alpha$. For $X\subseteq G$, write $\overline{X}=\sum_{x\in X}x$ in the integral group ring $\mathbb{Z}G$.

###### Lemma 2.1.

Let $G$ be a group and $D$ a nonempty proper subset of $G$. Let $a,b$ be nonnegative integers. Then the following statements are equivalent.

- (a) $D$ is an $(a,b)$-regular set of the generalized Cayley graph $GC(G,S,\alpha)$.

- (b) $|\alpha(x)S\cap D|=a$ for any $x\in D$, $|\alpha(x)S\cap D|=b$ for any $x\in G\setminus D$.

- (c) $\overline{\alpha(D)}\cdot\overline{S}=a\overline{D}+b\overline{G\setminus D}$.

- (d) $\overline{\alpha(D)}\cdot\overline{S}+(b-a)\overline{D}=b\overline{G}$.

###### Proof.

It is straightforward to verify that conditions (a) and (b) are equivalent, and that conditions (c) and (d) are equivalent. Next, we show that (b) and (c) are equivalent. Since $\alpha(S^{-1})=S$, we have

$$\displaystyle\overline{\alpha(D)}\cdot\overline{S} \displaystyle=\left(\sum_{d\in D}\alpha(d)\right)\left(\sum_{s\in S}s\right)=\sum_{d\in D}\sum_{s\in S}\alpha(d)s$$

$$\displaystyle=\sum_{x\in G}\left(\sum_{\begin{subarray}{c}(d,s)\in D\times S\\ \alpha(d)s=x\end{subarray}}1\right)x=\sum_{x\in G}\left(\sum_{\begin{subarray}{c}d\in D\\ d\in\alpha(x)S\end{subarray}}1\right)x$$

$$\displaystyle=\sum_{x\in G}|D\cap\alpha(x)S|\,x=\sum_{x\in D}|D\cap\alpha(x)S|\,x+\sum_{x\in G\setminus D}|D\cap\alpha(x)S|\,x$$

$$\displaystyle=a\,\overline{D}+b\,\overline{G\setminus D}.$$

Hence, conditions (b) and (c) are equivalent. ∎

Based on Lemma 2.1, we obtain the following special cases for perfect codes and total perfect codes.

###### Corollary 2.2.

Let $G$ be a group and $D$ a nonempty proper subset of $G$. Then

- (a) $D$ is a perfect code of the generalized Cayley graph $GC(G,S,\alpha)$ if and only if $\overline{\alpha(D)}\cdot\overline{S}+\overline{D}=\overline{G}.$

- (b) $D$ is a total perfect code of the generalized Cayley graph $GC(G,S,\alpha)$ if and only if $\overline{\alpha(D)}\cdot\overline{S}=\overline{G}.$

Corollary 2.2 provides necessary and sufficient conditions for perfect codes and total perfect codes in generalized Cayley graphs, respectively, as established in [7]. Combining Lemma 2.1 and Corollary 2.2, we obtain a relationship between perfect codes and $(0,b)$-regular sets in generalized Cayley graphs.

###### Corollary 2.3.

Let $G$ be a group and $H$ a subgroup of $G$. Let $b$ be a positive integer. Assume that $H$ is a perfect code of the generalized Cayley graph $GC(G,S_{1},\alpha)$. Then $H$ is a $(0,b)$-regular set of the generalized Cayley graph $GC(G,S_{2},\alpha)$ if and only if $\overline{\alpha(H)}\cdot\overline{S_{2}}=b\big(\overline{\alpha(H)}\cdot\overline{S_{1}}\big)$.

###### Lemma 2.4.

Let $G$ be a group and $S$ an $\alpha$-normal generalized Cayley subset of $G$. Let $b$ be a positive integer. Then a subset $D\subseteq G$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$ if and only if $Dg$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$ for every $g\in G$.

###### Proof.

Let $g\in G$. Since $S$ is an $\alpha$-normal generalized Cayley subset of $G$, the right translation $R_{g}:x\mapsto xg$ is an automorphism of $GC(G,S,\alpha)$, which maps $D$ to $Dg$. It follows that $D$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$ if and only if $Dg$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$. ∎

In the sequel, using a proof similar to that of  [15, Lemma 2.2], we have the following result for generalized Cayley graphs.

###### Lemma 2.5.

Let $b$ be a positive integer. If $D$ is a $(0,b)$-regular set of the generalized Cayley graph $GC(G,S,\alpha)$, then $|G|=|D|\left(1+\frac{|S|}{b}\right)$. Moreover, if $H$ is a subgroup $(0,b)$-regular set of $GC(G,S,\alpha)$, then $b$ divides $|S|$.

## 3 Subgroup $(0,b)$-regular set

In this section, firstly, we characterize when a proper subgroup of a group is a $(0,b)$-regular set of a generalized Cayley graph, in terms of coset decompositions.

###### Lemma 3.1.

Let $H$ be a subgroup of a group $G$ and $b$ a positive integer. If $H$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$, then $\alpha(H)=H$ and $H\cap S=\emptyset$. Moreover, there exists a subset $L\subseteq S$ such that $L\cup\{e\}$ forms a set of right coset representatives of $H$ in $G$.

###### Proof.

Since $H$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$, by Lemma 2.1, $|H\cap S|=0$, which implies $H\cap S=\emptyset$. And since every $g\in G\setminus H$ is adjacent to exactly $b$ vertices in $H$, we have $G\setminus H\subseteq\bigcup_{s\in S}\alpha(H)s.$ Note that for any $s_{1},s_{2}\in S$, either $\alpha(H)s_{1}=\alpha(H)s_{2}$ or $\alpha(H)s_{1}\cap\alpha(H)s_{2}=\emptyset$. Thus, there exists a subset $L=\{\ell_{1},\ell_{2},\dots,\ell_{r}\}\subseteq S$ such that

$$G\setminus H\subseteq\alpha(H)\ell_{1}\cup\alpha(H)\ell_{2}\cup\cdots\cup\alpha(H)\ell_{r},$$

where $\alpha(H)\ell_{i}\cap\alpha(H)\ell_{j}=\emptyset$ for any $1\leq i\neq j\leq r.$ This yields

$$G=H\cup\alpha(H)\ell_{1}\cup\alpha(H)\ell_{2}\cup\cdots\cup\alpha(H)\ell_{r}.$$

If $\alpha(H)=\alpha(H)\ell_{i}$ for some $1\leq i\leq r$, then there exists $h\in H$ such that $e=\alpha(h)\ell_{i}$, which implies that $e$ is adjacent to $h$, a contradiction to the assumption that $H$ is a $(0,b)$-regular set. Hence $\alpha(H)\cap\alpha(H)\ell_{i}=\emptyset$ for every $1\leq i\leq r$. Since

$$G=H\cup\alpha(H)\ell_{1}\cup\cdots\cup\alpha(H)\ell_{r},$$

it follows that $\alpha(H)\subseteq H$. As $|\alpha(H)|=|H|$, we obtain $\alpha(H)=H$. Consequently,

$$G=H\cup H\ell_{1}\cup\cdots\cup H\ell_{r}$$

and $L\cup\{e\}$ forms a set of right coset representatives of $H$ in $G$. ∎

###### Lemma 3.2.

Let $H$ be a subgroup of a group $G$ and $b$ a positive integer. If $H$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$, then for each $s\in S$, there exist exactly $b-1$ distinct elements $s_{1},s_{2},\dots,s_{b-1}\in S\setminus\{s\}$ such that

$$Hs_{1}=Hs_{2}=\cdots=Hs_{b-1}=Hs.$$

###### Proof.

On the one hand, by Lemma 3.1, we have $\alpha(H)=H$ and $H\cap S=\emptyset$. Fix $s\in S$. Since $H$ is a $(0,b)$-regular set and $e$ is adjacent to $s$, the vertex $s$ has exactly $b-1$ neighbors $h_{1},\ldots,h_{b-1}$ in $H\setminus\{e\}$. For each $1\leq i\leq b-1$, there is a unique $s_{i}\in S$ such that $s=\alpha(h_{i})s_{i}$. Clearly, $s_{i}\neq s$ for all $1\leq i\leq b-1$, and the elements $s_{1},\ldots,s_{b-1}$ are pairwise distinct. Since $\alpha(H)=H$, we have $Hs_{i}=Hs$ for each $1\leq i\leq b-1$.

On the other hand, let $t\in S\setminus\{s\}$ satisfy $Ht=Hs$. We have $s=ht$ for some $h\in H\setminus\{e\}$ and $h=\alpha(h^{\prime})$ for some $h^{\prime}\in H\setminus\{e\}$ as $\alpha(H)=H$. Hence $s=\alpha(h^{\prime})t$, which implies that $h^{\prime}$ is a neighbor of $s$ in $H\setminus\{e\}$. We have $h^{\prime}=h_{i}$ for some $i$ and thus $t=s_{i}$. Therefore, there are exactly $b-1$ distinct elements $s_{1},\ldots,s_{b-1}\in S\setminus\{s\}$ such that $Hs_{1}=\cdots=Hs_{b-1}=Hs$. ∎

###### Theorem 3.3.

Let $H$ be a proper subgroup of a group $G$ with $|G:H|=n$ and $S$ a generalized Cayley subset of $G$ induced by an involutory automorphism $\alpha$. Let $b$ be a positive integer. Then the following statements are equivalent.

- (a) $H$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$.

- (b) $\alpha(H)=H$ and there exists a subset $L=\{\ell_{1},\ell_{2},\ldots,\ell_{n-1}\}$ of $S$ such that $L\cup\{e\}$ is a set of right coset representatives of $H$ in $G$, and $S$ can be partitioned into subsets $S_{1},S_{2},\ldots,S_{n-1}$ such that $|S_{i}|=b$ and $S\cap H\ell_{i}=S_{i}$ for $1\leq i\leq n-1$.

- (c) $\alpha(H)=H$ and $S$ can be partitioned into $b$ subsets $T_{1},T_{2},\ldots,T_{b}$ such that $|T_{j}|=n-1$ for each $1\leq j\leq b$, and $T_{j}\cup\{e\}$ is a set of right coset representatives of $H$ in $G$.

###### Proof.

(a)$\Rightarrow$ (b). Since $H$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$, by Lemma 3.1, we have $\alpha(H)=H$, $S\cap H=\emptyset$ and there exists a subset $L=\{\ell_{1},\dots,\ell_{n-1}\}\subseteq S$ such that $L\cup\{e\}$ is a set of right coset representatives of $H$ in $G$. Hence there exists $\ell_{i}\in L$ such that $Hs=H\ell_{i}$ for each $s\in S$. By Lemma 3.2, each $\ell_{i}$ corresponds to exactly $b-1$ elements in $S\setminus\{\ell_{i}\}$ lying in the same right coset, say $\{\ell_{i,1},\dots,\ell_{i,b-1}\}$. Define $S_{i}=\{\ell_{i},\ell_{i,1},\dots,\ell_{i,b-1}\}$. Then $|S_{i}|=b$ and $\{S_{1},\dots,S_{n-1}\}$ is a partition of $S$.

(b)$\Rightarrow$ (c). Assume that (b) holds. Write $S_{i}=\{\ell_{i},\ell_{i,1},\dots,\ell_{i,b-1}\}$ for any $1\leq i\leq n-1$. Define $T_{j}=\{\ell_{1,j},\ell_{2,j},\dots,\ell_{n-1,j}\}$ for each $1\leq j\leq b-1$ and $T_{b}=\{\ell_{1},\dots,\ell_{n-1}\}$. Then $\{T_{1},\dots,T_{b}\}$ is a partition of $S$, and each $T_{j}\cup\{e\}$ is a set of right coset representatives of $H$ in $G$.

(c)$\Rightarrow$ (a). Assume that (c) holds. Let $u\in G\setminus H$. Since $T_{j}\cup\{e\}$ is a set of right coset representatives of $H$ in $G$ for each $1\leq j\leq b$, there exists a unique $s_{j}(u)\in T_{j}$ such that $Hs_{j}(u)=Hu$. Hence there exists a unique $h_{j}(u)\in H$ such that $u=h_{j}(u)s_{j}(u)$. Since $\alpha^{2}=\mathrm{id}$, we have $u=\alpha\bigl(\alpha(h_{j}(u))\bigr)s_{j}(u)$, which implies that $\alpha(h_{j}(u))$ is adjacent to $u$. In fact, these $b$ neighbors are pairwise distinct. Otherwise, if $\alpha(h_{i}(u))=\alpha(h_{j}(u))$ for some $i\neq j$, then $h_{i}(u)=h_{j}(u)$, and thus

$$s_{i}(u)=h_{i}(u)^{-1}u=h_{j}(u)^{-1}u=s_{j}(u),$$

contradicting the fact that $T_{i}$ and $T_{j}$ are disjoint. Thus, since $\alpha(H)=H$, $u$ has at least $b$ distinct neighbors in $H$.

It remains to show that $\{\alpha(h_{j}(u))\mid 1\leq j\leq b\}$ are all the neighbors of $u$ in $H$. Let $h\in H$ be any neighbor of $u$. Then $u=\alpha(h)s$ for some $s\in S$. Since $S=\cup_{j=1}^{b}T_{j}$, there is a unique $j$ such that $s\in T_{j}$, where $1\leq j\leq b.$ As $\alpha(h)\in H$, we have $Hs=Hu$. By the uniqueness of the representative of $Hu$ in $T_{j}$, it follows that $s=s_{j}(u)$. Hence $\alpha(h)=h_{j}(u)$, and thus $h=\alpha(h_{j}(u))$, which implies that every neighbor of $u$ in $H$ is one of $\alpha(h_{1}(u)),\ldots,\alpha(h_{b}(u))$.

Now we prove that no two vertices in $H$ are adjacent. Otherwise, there exists some vertex $h_{1}\in H$ such that $h_{1}$ is adjacent to $h_{2},$ where $h_{2}\in H.$ Then there exists $s\in S$ such that $\alpha(h_{1}^{-1})h_{2}=s.$ Since $S=\cup_{j=1}^{b}T_{j}$, there is a unique $j$ such that $s\in T_{j}$. We have $Hs=H\alpha(h_{1}^{-1})h_{2}=H$ by $\alpha(H)=H,$ which contradicts the fact that $T_{j}\cup\{e\}$ is a set of right coset representatives of $H$ in $G$. Hence $H$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$. ∎

To further interpret $(0,b)$-regular sets in a graph-theoretic framework, we recall the notion of graph coverings. A graph $\Gamma$ is called a $b$-cover of a graph $\Sigma$ if there exists a surjective homomorphism $f\colon\Gamma\to\Sigma$ such that $|N_{\Gamma}(u)\cap f^{-1}(y)|=b$ for every $\{x,y\}\in E(\Sigma)$ and all $u\in f^{-1}(x)$. And the corresponding homomorphism $f$ is called a $b$-covering from $\Gamma$ to $\Sigma$. In particular, if $f$ is $m$-to-$1$ for some integer $m\geq b$, then $f$ is called an $m$-fold $b$-covering and the graph $\Gamma$ is called an $m$-fold $b$-cover of $\Sigma$. Moreover, for $x\in V(\Sigma)$, the set $f^{-1}(x)$ is called the fibre of $x$, and

$$f^{-1}(\{x,y\})=\{\{u,v\}\in E(\Gamma)\mid\{f(u),f(v)\}=\{x,y\}\}$$

is called the fibre of the edge $\{x,y\}$.

We now summarize several basic properties of a $b$-covering $f\colon\Gamma\to\Sigma$. Firstly, the fibre of each vertex in $\Sigma$ is an independent set. Secondly, for any two vertices $u,v\in V(\Sigma)$, if $u$ is adjacent to $v$, then the induced subgraph $\Gamma[f^{-1}(u)\cup f^{-1}(v)]$ is a $b$-regular bipartite graph. If $u$ is not adjacent to $v$, then the induced subgraph $\Gamma[f^{-1}(u)\cup f^{-1}(v)]$ is an empty graph. Furthermore, for any $\{x,y\}\in E(\Sigma)$, counting edges between the vertex-fibres $f^{-1}(x)$ and $f^{-1}(y)$ shows that $|f^{-1}(x)|=|f^{-1}(y)|$. Hence, if $\Sigma$ is connected and has at least two vertices, then all vertex-fibres have equal size, and $f$ is an $m$-fold $b$-covering for some integer $m$.

###### Example 3.4.

The graphs $C_{6}$ and $K_{2}$ are shown in Figure 1. Define $f:u_{1},u_{2},u_{3}\mapsto w_{1}$ and $v_{1},v_{2},v_{3}\mapsto w_{2}$. Then $f$ is a $3$-fold $2$-covering from $C_{6}$ to $K_{2}$.

Figure 1: $C_{6}$ and $K_{2}$

The following lemma characterizes the relationship between $(0,b)$-regular sets and $b$-coverings. Since the proof was omitted in [15], we include a concise proof here.

###### Lemma 3.5 ([15]).

Let $\Gamma$ and $\Sigma$ be two graphs, and let $b$ be a positive integer. Then the following hold.

- (a) If $f$ is a $b$-covering from $\Gamma$ to $\Sigma$, and $D$ is a $(0,1)$-regular set of $\Sigma$, then $f^{-1}(D)$ is a $(0,b)$-regular set of $\Gamma$.

- (b) If $\Gamma$ is a $d$-regular graph, where $d\geq 1,$ and $D_{1},D_{2},\dots,D_{n}$ are pairwise disjoint $(0,b)$-regular sets of $\Gamma$, then the induced subgraph $\Gamma[\bigcup_{\ell=1}^{n}D_{\ell}]$ is an $m$-fold $b$-cover of the complete graph $K_{n}$, where $m=|D_{\ell}|=\frac{b|V(\Gamma)|}{b+d}.$

###### Proof.

(a) Assume that $f$ is a $b$-covering from $\Gamma$ to $\Sigma$, and let $D$ be a $(0,1)$-regular set of $\Sigma$. For any vertex $u\in V(\Gamma)\setminus f^{-1}(D)$, let $v=f(u)\notin D$. Since $D$ is a $(0,1)$-regular set of $\Sigma$, the vertex $v$ has exactly one neighbor $x$ in $D$. By the definition of $b$-coverings, we have $|N_{\Gamma}(u)\cap f^{-1}(x)|=b.$ Since $f^{-1}(x)\subseteq f^{-1}(D)$, it follows that $u$ has exactly $b$ neighbors in $f^{-1}(D)$. Let $w\in f^{-1}(D)$ and $z=f(w)\in D$. Since $z$ has no neighbors in $D$, it follows that $w$ has no neighbors in $f^{-1}(D)$. Thus, $f^{-1}(D)$ is a $(0,b)$-regular set of $\Gamma$.

(b) Let $\Gamma$ be a $d$-regular graph, and let $D_{1},D_{2},\dots,D_{n}$ be pairwise disjoint $(0,b)$-regular sets of $\Gamma$. For each $D_{i}$, counting edges between $D_{i}$ and $V(\Gamma)\setminus D_{i}$ gives $d|D_{i}|=b\big(|V(\Gamma)|-|D_{i}|\big),$ which yields $|D_{i}|=\frac{b|V(\Gamma)|}{b+d}.$

We now show that the induced subgraph $\Gamma\left[\bigcup_{\ell=1}^{n}D_{\ell}\right]$ is an $m$-fold $b$-cover of $K_{n}$, where $m=|D_{\ell}|$. Since the sets $D_{1},\dots,D_{n}$ are pairwise disjoint $(0,b)$-regular sets, each induced subgraph $\Gamma[D_{i}\cup D_{j}]$ is a $b$-regular bipartite graph for any $i\neq j$. Denote by $V(K_{n})=\{v_{1},\dots,v_{n}\}$. Define a surjective mapping

$$f\colon\Gamma\left[\bigcup_{\ell=1}^{n}D_{\ell}\right]\to K_{n}$$

by sending every vertex in $D_{i}$ to $v_{i}$. It is straightforward to verify that $f$ is a graph homomorphism. Moreover, for any two adjacent vertices $v_{i},v_{j}$ in $K_{n}$ and any vertex $u\in D_{i}$, we have $|N_{\Gamma[\cup_{\ell=1}^{n}D_{\ell}]}(u)\cap D_{j}|=b.$ Therefore, $\Gamma\left[\bigcup_{\ell=1}^{n}D_{\ell}\right]$ is an $m$-fold $b$-cover of $K_{n}$, where $m=|D_{\ell}|=\frac{b|V(\Gamma)|}{b+d}.$ ∎

In particular, for $\alpha$-normal generalized Cayley subsets, we give a characterization of subgroup $(0,b)$-regular sets in terms of $b$-coverings.

###### Theorem 3.6.

Let $H$ be a proper subgroup of a group $G$ and $S$ an $\alpha$-normal generalized Cayley subset of $G.$ Let $b$ be a positive integer. Then $H$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$ if and only if there exists a $b$-covering $f$ from $GC(G,S,\alpha)$ to $K_{n}$ such that $H$ is a vertex-fibre of $f$, where $n=|G:H|$.

###### Proof.

Let $n=|G:H|$. Suppose that $H$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$. By Lemma 2.4, every right coset $Hs$ with $s\in S$ is also a $(0,b)$-regular set of $GC(G,S,\alpha)$. Moreover, by Theorem 3.3, there exists a subset $L=\{\ell_{1},\ell_{2},\ldots,\ell_{n-1}\}\subseteq S$ such that $L\cup\{e\}$ is a set of right coset representatives of $H$ in $G$. Thus, $H,H\ell_{1},H\ell_{2},\ldots,H\ell_{n-1}$ are pairwise disjoint $(0,b)$-regular sets of $GC(G,S,\alpha).$ Applying Lemma 3.5(b), we obtain an $|H|$-fold $b$-covering $f$ from $GC(G,S,\alpha)$ to $K_{n}$ whose vertex-fibres are $H$ and $H\ell_{i}$, where $1\leq i\leq n-1$.

Conversely, suppose that there exists a $b$-covering $f$ from $GC(G,S,\alpha)$ to $K_{n}$ such that $H$ is a vertex fibre of $f$. Write $H=f^{-1}(x)$ for some $x\in V(K_{n})$. Since $\{x\}$ is a $(0,1)$-regular set of $K_{n}$, Lemma 3.5(a) implies that $H$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$. ∎

Next, we consider the conditions under which a proper normal subgroup of a group is a $(0,b)$-regular set of a generalized Cayley graph.

###### Theorem 3.7.

Let $\alpha$ be an involutory automorphism of a group $G$ and $H$ a proper normal subgroup of $G$ such that $\alpha(H)=H$. Let $b$ be a positive even integer with $b\leq\mathcal{L}(H)$. Then $H$ is a $(0,b)$-regular set of $(G,\alpha)$.

###### Proof.

Let $|G:H|=n$ and $L=\{e,a_{1},\ldots,a_{n-1}\}$ be a set of right coset representatives of $H$ in $G$. Assume $|Ha_{i}\cap\Omega_{\alpha}(G)|=m_{i}$ for $1\leq i\leq n-1$. Let $\sigma$ be a permutation on $\{1,2,\ldots,n-1\}$ such that $H\alpha(a_{i}^{-1})=Ha_{\sigma(i)}$. Since $H$ is a normal subgroup of $G$ and $\alpha(H)=H$, we have

$$Ha_{\sigma^{2}(i)}=H\alpha(a_{\sigma(i)}^{-1})=\alpha(Ha_{\sigma(i)}^{-1})=\alpha(Ha_{\sigma(i)})^{-1}=\alpha(H\alpha(a_{i}^{-1}))^{-1}=Ha_{i}.$$

It follows that $\sigma$ is the identity permutation or an involution. Assume $\sigma$ fixes $t$ integers in $\{1,2,\ldots,n-1\}$. Then $0\leq t\leq n-1$ and $n-1-t$ is even. Let $\ell=\frac{n-1-t}{2}$. Without loss of generality, we assume

$$\sigma(i)=\begin{cases}i,\quad\quad\quad i\leq t,\\ i+\ell,\quad t<i\leq t+\ell,\\ i-\ell,\quad t+\ell<i\leq n-1.\end{cases}$$

Then

$$\alpha(Ha_{i})^{-1}=H\alpha(a_{i}^{-1})=Ha_{\sigma(i)}=Ha_{i}~\text{for}~0<i\leq t$$

and

$$\alpha(Ha_{t+j})^{-1}=H\alpha(a_{t+j}^{-1})=Ha_{\sigma(t+j)}=Ha_{t+j+\ell}~\text{for}~0<j\leq\ell.$$

If $i>t$, then $\sigma(i)\neq i$. In this case, we first show that $Ha_{i}\cap T_{\alpha}(G)=\emptyset$. Suppose, to the contrary, that there exists some $x\in Ha_{i}\cap T_{\alpha}(G)$. Since $x\in T_{\alpha}(G)$, we have $\alpha(x^{-1})=x$. Moreover, since $x\in Ha_{i}$ and $\alpha(H)=H$, we have

$$\alpha(x^{-1})\in\alpha((Ha_{i})^{-1})=\alpha(a_{i}^{-1}H)=\alpha(a_{i}^{-1})H=H\alpha(a_{i}^{-1})=Ha_{\sigma(i)}.$$

Hence $x\in Ha_{i}\cap Ha_{\sigma(i)}$, which implies $Ha_{i}=Ha_{\sigma(i)}$, a contradiction to $\sigma(i)\neq i$. Therefore, $Ha_{i}\cap T_{\alpha}(G)=\emptyset$, which implies that $Ha_{i}\subseteq\mho_{\alpha}(G)$ for any $i>t.$

For any even integer $b$ with $b\leq\mathcal{L}(H)$, now we construct a subset $S_{i}\subseteq Ha_{i}$ of size $b$ for each $i$.

- ∙\bullet When $i\leq t$ and $m_{i}\geq b$, choose any $b$ elements of $Ha_{i}\cap\Omega_{\alpha}(G)$.

- ∙\bullet When $i\leq t$, $m_{i}<b$ and $b-m_{i}$ is even, let $S_{i}$ be the disjoint union of $m_{i}$ elements of $Ha_{i}\cap\Omega_{\alpha}(G)$ and $\frac{b-m_{i}}{2}$ pairs $\{x,\alpha(x^{-1})\}$ from $Ha_{i}\cap\mho_{\alpha}(G)$.

- ∙\bullet When $i\leq t$, $m_{i}<b$ and $b-m_{i}$ is odd, we have $m_{i}\geq 1$. Let $S_{i}$ be the disjoint union of $m_{i}-1$ elements of $Ha_{i}\cap\Omega_{\alpha}(G)$ and $\frac{b+1-m_{i}}{2}$ pairs $\{x,\alpha(x^{-1})\}$ from $Ha_{i}\cap\mho_{\alpha}(G)$.

- ∙\bullet When $t<i\leq t+\ell$, choose any subset $S_{i}\subseteq Ha_{i}$ of size $b$.

- ∙\bullet When $i>t+\ell$, define $S_{i}=\alpha(S_{i-\ell})^{-1}$.

Let $S=\cup_{i=1}^{n-1}S_{i}$. By the construction of $S_{i}$, we have $S\cap\omega_{\alpha}(G)=\emptyset$ and $\alpha(S^{-1})=S$, which implies that $S$ is a generalized Cayley subset of $G$ with respect to $\alpha$. For each $1\leq i\leq n-1,$ choose $s_{i}\in S_{i}$. Then $Hs_{i}=Ha_{i}.$ Thus, $\{e,s_{1},\ldots,s_{n-1}\}$ is a set of right coset representatives of $H$ in $G$. Since $S\cap Hs_{i}=S\cap Ha_{i}=S_{i}$ and $|S_{i}|=b$ for every $1\leq i\leq n-1,$ Theorem 3.3 implies that $H$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$. ∎

###### Lemma 3.8 ([7]).

Let $G$ be a group and $\alpha$ an involutory automorphism of $G$. Let $H$ be a proper subgroup of $G$. Then $H$ is a perfect code of $G$ with respect to $\alpha$ if and only if $\alpha(H)=H$, and for any $x\in G\setminus H$ with $x\alpha(x)\in H$ and $\frac{|H|}{|H^{x}\cap H|}$ being odd, there exists $y\in Hx$ such that $y\in\Omega_{\alpha}(G)$.

By Lemma 3.8, if $H$ is a normal subgroup of $G$, then $H$ is a perfect code of $G$ with respect to $\alpha$ if and only if $\alpha(H)=H$, and for any $x\in G\setminus H$ with $x\alpha(x)\in H$, there exists $y\in Hx$ such that $y\in\Omega_{\alpha}(G)$.

###### Theorem 3.9.

Let $\alpha$ be an involutory automorphism of a group $G$ and $H$ a proper normal subgroup of $G$. Let $b$ be an odd integer with $1\leq b\leq|H|$. If $H$ is a $(0,b)$-regular set of $(G,\alpha)$, then $H$ is a perfect code of $(G,\alpha)$.

###### Proof.

Assume that $H$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$. By Theorem 3.3 (c), $\alpha(H)=H$ and $S$ admits a decomposition $S=\bigcup_{i=1}^{b}T_{i}$, where each $T_{i}\cup\{e\}$ is a set of right coset representatives of $H$ in $G$. To apply Lemma 3.8, it suffices to show that, for every $g\in G\setminus H$, if $g\alpha(g)\in H,$ then $Hg\cap\Omega_{\alpha}(G)\neq\emptyset$. Suppose $g\in G\setminus H$ satisfies $g\alpha(g)\in H$. For each $1\leq i\leq b$, there exists a unique element $s_{i,j_{i}}\in T_{i}$ such that $g\in Hs_{i,j_{i}}$. Set $T=\{s_{i,j_{i}}\in S\mid Hg=Hs_{i,j_{i}}\}$. Then $T\subseteq S$ and $|T|=b$. Since $g\alpha(g)\in H$,

$$Hs_{i,j_{i}}=Hg=H\alpha(g^{-1})=\alpha(Hg)^{-1}=\alpha(Hs_{i,j_{i}})^{-1}=H\alpha(s_{i,j_{i}})^{-1}.$$

Thus $\alpha(s_{i,j_{i}})^{-1}\in T$ if $s_{i,j_{i}}\in T$, which implies that $\alpha(T^{-1})=T$. Observe that $S\cap\omega_{\alpha}(G)=\emptyset$, hence $T\subseteq\Omega_{\alpha}(G)\cup\mho_{\alpha}(G)$. Since $|T|=b$ is odd and $T\cap\mho_{\alpha}(G)$ is a union of pairs $\{x,\alpha(x^{-1})\}$, it follows that $T\cap\Omega_{\alpha}(G)\neq\emptyset$. Thus, $Hg\cap\Omega_{\alpha}(G)\neq\emptyset$. By Lemma 3.8, $H$ is a perfect code of $(G,\alpha)$. ∎

When $b$ is odd, Theorem 3.9 shows that being a perfect code of $(G,\alpha)$ is a necessary condition for a proper normal subgroup $H$ of $G$ to be a $(0,b)$-regular set of $(G,\alpha)$. We now turn to sufficient conditions under which $H$ becomes a $(0,b)$-regular set of $(G,\alpha)$ for an odd integer $b$. Since the proof of the following theorem is essentially the same as that of Theorem 3.7, we present only a shortened version here.

###### Theorem 3.10.

Let $\alpha$ be an involutory automorphism of a group $G$ and $H$ a proper normal subgroup of $G$. If $H$ is a perfect code of $(G,\alpha)$, then $H$ is a $(0,b)$-regular set of $(G,\alpha)$ for each odd integer $b$ with $1\leq b\leq\mathcal{L}(H)$.

###### Proof.

Assume $H$ is a perfect code of $(G,\alpha)$. By Lemma 3.8, $\alpha(H)=H$, and for any $x\in G\setminus H$ such that $x\alpha(x)\in H$, there exists $y\in Hx$ such that $y\in\Omega_{\alpha}(G)$.

Let $|G:H|=n$ and $L=\{e,a_{1},\ldots,a_{n-1}\}$ be a set of right coset representatives of $H$ in $G$. Assume $|Ha_{i}\cap\Omega_{\alpha}(G)|=m_{i}$ for $1\leq i\leq n-1$. Let $\sigma$ be a permutation on $\{1,2,\ldots,n-1\}$ such that $H\alpha(a_{i}^{-1})=Ha_{\sigma(i)}$. As in the proof of Theorem 3.7, $\sigma$ is either the identity permutation or an involution and we assume

$$\sigma(i)=\begin{cases}i,\quad\quad\quad i\leq t,\\ i+\ell,\quad t<i\leq t+\ell,\\ i-\ell,\quad t+\ell<i\leq n-1,\end{cases}$$

where $\ell=\frac{n-1-t}{2}$. Then $H\alpha(a_{i}^{-1})=Ha_{i}~\text{for}~0<i\leq t$ and $H\alpha(a_{t+j}^{-1})=Ha_{t+j+\ell}~\text{for}~0<j\leq\ell$. For any $i\leq t$, the condition $H\alpha(a_{i}^{-1})=Ha_{i}$ implies $a_{i}\alpha(a_{i})\in H$. Since $H$ is a perfect code of $(G,\alpha)$, Lemma 3.8 ensures that $Ha_{i}\cap\Omega_{\alpha}(G)\neq\emptyset$, and hence $m_{i}\geq 1$. For any $i>t$, the same argument as in the proof of Theorem 3.7 shows that $Ha_{i}\subseteq\mho_{\alpha}(G)$.

Let $b$ be an odd integer with $1\leq b\leq\mathcal{L}(H)$. For each coset $Ha_{i}$, we construct a subset $S_{i}\subseteq Ha_{i}$ of size $b$ as follows.

- ∙\bullet When $i\leq t$ and $m_{i}\geq b$, choose any $b$ elements of $Ha_{i}\cap\Omega_{\alpha}(G)$.

- ∙\bullet When $i\leq t$, $1\leq m_{i}<b$ and $b-m_{i}$ is even, let $S_{i}$ be the disjoint union of $m_{i}$ elements of $Ha_{i}\cap\Omega_{\alpha}(G)$ and $\frac{b-m_{i}}{2}$ pairs $\{x,\alpha(x^{-1})\}$ from $Ha_{i}\cap\mho_{\alpha}(G)$.

- ∙\bullet When $i\leq t$, $1\leq m_{i}<b$ and $b-m_{i}$ is odd, let $S_{i}$ be the disjoint union of $m_{i}-1$ elements of $Ha_{i}\cap\Omega_{\alpha}(G)$ and $\frac{b+1-m_{i}}{2}$ pairs $\{x,\alpha(x^{-1})\}$ from $Ha_{i}\cap\mho_{\alpha}(G)$.

- ∙\bullet When $t<i\leq t+\ell$, choose any subset $S_{i}\subseteq Ha_{i}$ of size $b$.

- ∙\bullet When $i>t+\ell$, define $S_{i}=\alpha(S_{i-\ell})^{-1}$.

Let $S=\bigcup_{i=1}^{n-1}S_{i}$. Then $S$ is a generalized Cayley subset of $G$ with respect to $\alpha$ satisfying the condition (c) of Theorem 3.3. By Theorem 3.3, it follows that $H$ is a $(0,b)$-regular set of $(G,\alpha)$. ∎

Based on Theorems 3.9 and 3.10, we obtain the following corollary.

###### Corollary 3.11.

Let $\alpha$ be an involutory automorphism of a group $G$ and $H$ a proper normal subgroup of $G$. Let $b$ be an odd integer with $1\leq b\leq\mathcal{L}(H)$. Then $H$ is a $(0,b)$-regular set of $(G,\alpha)$ if and only if $H$ is a perfect code of $(G,\alpha)$.

###### Remark 3.12.

When $G$ is abelian, Theorem 3.7 and Corollary 3.11 reduce to Lemma 2.11 in [12]. Thus, Lemma 2.11 in [12] can be viewed as a special case of our results.

Finally, we establish a relation between subgroup $(0,b)$-regular sets and subgroup $(a,b)$-regular sets for certain values of $a$. Let $H$ be a subgroup of a group $G,$ and let $\alpha$ be an involutory automorphism of $G$. Define

$$\mathcal{A}_{\alpha}(H)=\left\{|T|\mid T\subseteq H-\omega_{\alpha}(G)\text{ and }\alpha(T^{-1})=T\right\}.$$

###### Theorem 3.13.

Let $\alpha$ be an involutory automorphism of a group $G$ and $H$ a proper subgroup of $G$. Let $a$ be a nonnegative integer with $a\in\mathcal{A}_{\alpha}(H)$ and $b$ a positive integer. Then $H$ is a $(0,b)$-regular set of $(G,\alpha)$ if and only if $\alpha(H)=H$ and $H$ is an $(a,b)$-regular set of $(G,\alpha)$.

###### Proof.

Firstly, suppose that $\alpha(H)=H$ and $H$ is an $(a,b)$-regular set of $GC(G,S,\alpha)$ for some generalized Cayley subset $S$ of $G$ induced by $\alpha$. By Lemma 2.1, $|H\cap\alpha(g)S|=a$ for every $g\in H$ and $|H\cap\alpha(g)S|=b$ for every $g\in G\setminus H$. Set $T=S-H$. Since $S\cap\omega_{\alpha}(G)=\emptyset$, we have $T\cap\omega_{\alpha}(G)=\emptyset$. Moreover, since $\alpha(H)=H$,

$$\alpha(T^{-1})=\alpha\bigl((S-H)^{-1}\bigr)=\alpha(S^{-1})-\alpha(H^{-1})=S-H=T.$$

Thus $T$ is a generalized Cayley subset of $G$ induced by $\alpha$.

Observe that $|H\cap\alpha(g)T|=|\alpha(g^{-1})H\cap T|=|H\cap T|=0$ for every $g\in H$. Since $\alpha(g)\notin H$ for every $g\in G\setminus H$, the coset $\alpha(g)H$ is disjoint from $H$. Hence

$$H\cap\alpha(g)(S\cap H)=\emptyset,$$

and consequently

$$|H\cap\alpha(g)T|=|H\cap\alpha(g)S|-|H\cap\alpha(g)(S\cap H)|=|H\cap\alpha(g)S|=b.$$

By Lemma 2.1, $H$ is a $(0,b)$-regular set of $GC(G,T,\alpha)$. Therefore, $H$ is a $(0,b)$-regular set of $(G,\alpha)$.

Conversely, suppose that $H$ is a $(0,b)$-regular set of $GC(G,T,\alpha)$ for some generalized Cayley subset $T$ of $G$ induced by $\alpha$. By Lemma 3.1, $\alpha(H)=H$ and $H\cap T=\emptyset$. Moreover, by Lemma 2.1, $|H\cap\alpha(g)T|=0$ for every $g\in H$ and $|H\cap\alpha(g)T|=b$ for every $g\in G\setminus H$.

Since $a\in\mathcal{A}_{\alpha}(H)$, there exists a subset $T^{\prime}\subseteq H-\omega_{\alpha}(G)$ such that $|T^{\prime}|=a$ and $\alpha((T^{\prime})^{-1})=T^{\prime}$. Set $S=T\cup T^{\prime}$. Then $S\cap\omega_{\alpha}(G)=\emptyset$. Since $T\cap H=\emptyset$ and $T^{\prime}\subseteq H$, the union $T\cup T^{\prime}$ is disjoint, which implies that

$$\alpha(S^{-1})=\alpha(T^{-1})\cup\alpha((T^{\prime})^{-1})=T\cup T^{\prime}=S.$$

Hence $S$ is a generalized Cayley subset of $G$ induced by $\alpha$. Note that $|H\cap S|=|H\cap T^{\prime}|=|T^{\prime}|=a$. Thus, for every $g\in H$,

$$|H\cap\alpha(g)S|=|\alpha(g^{-1})H\cap S|=|H\cap S|=a.$$

Since $\alpha(H)=H,$ we have $\alpha(g)\notin H$ for every $g\in G\setminus H$, which implies that the coset $\alpha(g)H$ is disjoint from $H$. Consequently, $H\cap\alpha(g)T^{\prime}\subseteq H\cap\alpha(g)H=\emptyset$. Therefore,

$$|H\cap\alpha(g)S|=|H\cap\alpha(g)T|=b.$$

By Lemma 2.1, $H$ is an $(a,b)$-regular set of $GC(G,S,\alpha)$. Thus $H$ is an $(a,b)$-regular set of $(G,\alpha)$. ∎

## 4 $(0,b)$-regular sets in connected generalized Cayley graphs

In this section, we investigate $(0,b)$-regular sets in connected generalized Cayley graphs using equitable partitions.

Let $\Gamma$ be a graph with vertex set $V(\Gamma)$ and edge set $E(\Gamma)$, and let $A(\Gamma)$ denote its adjacency matrix. A partition $\pi=\{V_{1},V_{2},\dots,V_{r}\}$ of $V(\Gamma)$ is called an equitable partition if there exists an $r\times r$ matrix $M=(m_{ij})$, called the quotient matrix of $\pi$, such that every vertex in $V_{i}$ has exactly $m_{ij}$ neighbors in $V_{j}$ for all $1\leq i,j\leq r$.

Let $\Gamma$ be a connected $d$-regular graph. An equitable partition $\pi$ is called a $\mu$-equitable partition if all eigenvalues of its quotient matrix $M$, except the principal eigenvalue $d$, are equal to $\mu$. A nonempty proper subset $D\subseteq V(\Gamma)$ is called a $\mu$-perfect set of $\Gamma$ if $\{D,V(\Gamma)\setminus D\}$ forms a $\mu$-equitable partition of $\Gamma$.

###### Lemma 4.1 ([2]).

Let $\Gamma$ be a connected regular graph and $\pi=\{V_{1},V_{2},\ldots,V_{r}\}$ a partition of $V(\Gamma)$ with $r\geq 2$. If $\pi$ is $\mu$-equitable, then each $V_{i}$ is a $\mu$-perfect set of $\Gamma$. Conversely, if every $V_{i}$ is a $\mu$-perfect set of $\Gamma$, then $\pi$ is $\mu$-equitable.

###### Lemma 4.2 ([15]).

Let $\Gamma$ be a connected regular graph and $\pi=\{V_{1},V_{2},\dots,V_{r}\}$ a $(-b)$-equitable partition of $V(\Gamma)$ with $r\geq 2$. If for some $i$, $V_{i}$ is an independent set of $\Gamma$ , then $b$ is a positive integer and $V_{i}$ is a $(0,b)$-regular set of $\Gamma$.

###### Theorem 4.3.

Let $H$ be a proper subgroup of a group $G$ and $S$ an $\alpha$-normal generalized Cayley subset of $G$ such that $GC(G,S,\alpha)$ is connected. Let $b$ be an integer with $1\leq b\leq|S|$. Then the following statements are equivalent.

- (a) $H$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$.

- (b) $\alpha(H)=H$, $H\cap S=\emptyset$ and $GC(G,S,\alpha)$ admits a $(-b)$-equitable partition into $|G:H|$ blocks, one of which is $H$.

- (c) For each integer $0\leq a\leq\frac{|S|}{b}-1$, there exists an $(ab,(a+1)b)$-regular set of $GC(G,S,\alpha)$ consisting of $a+1$ right cosets of $H$, one of which is $H$.

###### Proof.

Let $|G:H|=n$. We establish the equivalence by proving $(a)\Leftrightarrow(b)$ and $(a)\Leftrightarrow(c)$.

(a)$\Rightarrow$(b). Since $H$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$, by Lemma 3.1, we have $\alpha(H)=H$ and $H\cap S=\emptyset$. Moreover, there exists a subset $L=\{\ell_{1},\ell_{2},\dots,\ell_{n-1}\}\subseteq S$ such that $L\cup\{e\}$ is a set of right coset representatives of $H$ in $G$. By Lemma 2.4, each $H\ell_{i}$ is also a $(0,b)$-regular set of $GC(G,S,\alpha)$. Thus, for each right coset $H\ell_{i}$, the induced partition $\{H\ell_{i},G\setminus H\ell_{i}\}$ has quotient matrix

$$\begin{pmatrix}0&|S|\\ b&|S|-b\end{pmatrix},$$

whose non-principal eigenvalue is $-b$. Hence each $H\ell_{i}$ is a $(-b)$-perfect set of $GC(G,S,\alpha)$. Applying Lemma 4.1, we obtain that $\{H,H\ell_{1},\dots,H\ell_{n-1}\}$ forms a $(-b)$-equitable partition of $GC(G,S,\alpha)$.

(b)$\Rightarrow$(a). If there exist $x,y\in H$ such that $x$ is adjacent to $y$, then $\alpha(x^{-1})y\in S$. Since $\alpha(H)=H$, we obtain $\alpha(x^{-1})y\in H\cap S$, which contradicts the assumption that $H\cap S=\emptyset$. Thus $H$ is an independent set of $GC(G,S,\alpha)$. By Lemma 4.2, $H$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$.

(a)$\Rightarrow$(c). From the construction in (a)$\Rightarrow$(b), $\{H,H\ell_{1},\dots,H\ell_{n-1}\}$ is a $(-b)$-equitable partition of $GC(G,S,\alpha)$, where each right coset $H\ell_{i}$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$. By Lemma 2.5, $b$ divides $|S|$. For each $0\leq a\leq\frac{|S|}{b}-1$, define $H_{a}=\bigcup_{i=0}^{a}H\ell_{i}$ with $H\ell_{0}=H$. A direct counting argument shows that each vertex in $H_{a}$ has $ab$ neighbors in $H_{a}$, and each vertex in $G\setminus H_{a}$ has $(a+1)b$ neighbors in $H_{a}$. Thus $H_{a}$ is an $(ab,(a+1)b)$-regular set of $GC(G,S,\alpha)$.

(c)$\Rightarrow$(a). Taking $a=0$ yields that $H$ is a $(0,b)$-regular set of $GC(G,S,\alpha)$. ∎

###### Remark 4.4.

In [8], the connectivity of generalized Cayley graphs was characterized. The generalized Cayley graph $GC(G,S,\alpha)$ is connected if and only if $G=\langle S\rangle$, $|G:\langle SS^{-1}\rangle|\leq 2$, and $\alpha(\langle SS^{-1}\rangle)=\langle SS^{-1}\rangle$. In fact, if $GC(G,S,\alpha)$ is connected and $\langle SS^{-1}\rangle\neq G$, then $GC(G,S,\alpha)$ is bipartite with bipartition $\langle SS^{-1}\rangle$ and $\langle SS^{-1}\rangle s$ for any $s\in S$. Thus, the subgroup $\langle SS^{-1}\rangle$ is a $(0,|S|)$-regular set of $GC(G,S,\alpha)$.

Data availability No data was used for the research described in the paper.

Declarations

Conflict of interest The authors declare that they have no conflict of interest to this paper.
