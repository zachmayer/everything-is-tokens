---
url: https://arxiv.org/abs/2611.25785v1
published: 2026-11-19T09:15:40+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Coxeter Group Symmetries of Frieze Patterns

Coxeter group symmetries of frieze patterns are investigated through their relation to $2\times n$ matrices and the associated Plücker coordinates. For odd order $n$, the symmetric group acts on the set of friezes, while for even $n$, the dihedral subgroup acts. We further show that a larger group acts when $n=6$.

## 1. Introduction

The study of frieze patterns was initiated by Coxeter [6]. In his original formulation, a frieze pattern is represented as an infinite planar array of numbers arranged in staggered rows. A frieze pattern of order $n$ is a grid of numbers with $n+1$ rows as in Figure 1, where the first and last rows (row $0$ and row $n$) are composed entirely of zeros, while the second and second-to-last rows (row $1$ and row $n-1$) consist entirely of ones. In other words, for any integer $i$, we have

$$f_{i,i}=f_{i,i+n}=0,\quad f_{i,i+1}=f_{i,i+n-1}=1.$$

The internal entries of the frieze are governed by the “unimodular rule”; given any four adjacent elements arranged in a diamond configuration,

$$\begin{array}[]{ccc}&f_{i+1,j}&\\ f_{i,j}&&f_{i+1,j+1},\\ &f_{i,j+1}&\end{array}$$

the relation

$$f_{i,j}f_{i+1,j+1}-f_{i+1,j}f_{i,j+1}=1$$

must hold for $i<j<i+n$. By the unimodular rule (2), providing $n-3$ diagonal entries $f_{1,3},f_{1,4},\dots,f_{1,n-1}$ is sufficient to determine all other entries [6].

Figure 1. A frieze pattern of order $n$ arranged in staggered rows.

In their foundational work [5], Conway and Coxeter proved that every frieze pattern of order $n$ whose non-trivial entries $\{f_{i,i+k}\,;\,i\in\mathbb{Z},k=2,3,\ldots,n-2\}$ are positive integers corresponds uniquely to a triangulation of a convex $n$-gon. The entries in the first non-trivial row (“quiddity”[5]) $\{f_{i,i+2}\,;\,i=1,2,\ldots,n\}$ represent the number of triangles incident to each vertex of the polygon. Since then, frieze patterns have been studied in connection with geometry and combinatorics [12, 14]. Recently, the introduction of cluster algebras [7] brought increasing attention to the subject, as Conway-Coxeter friezes give a natural realization of a cluster algebra of type $A_{n-3}$.

As noted by Coxeter[6], if we assume that the entries $f_{i,j}$ are non-zero for $i<j<i+n$, the following property holds:

###### Proposition 1 (cf. [6]).

For a frieze of order $n$, let $f_{i,j}$ be its entries. If $f_{i,j}\neq 0$ for all $i<j<i+n$, then the Plücker relation

$$f_{i,j}f_{k,\ell}-f_{i,k}f_{j,\ell}+f_{i,\ell}f_{j,k}=0$$

is satisfied for any integers $i\leq j\leq k\leq\ell\leq i+n$.

A proof of Proposition 1 can be found in [11] (answer to exercise 2.3.4.6-4).

The Plücker relations (3) are fundamental to the geometry of Grassmannians. From this perspective, a frieze pattern can be viewed as a realization of the coordinate ring of the Grassmannian

$$\mathrm{Gr}(2,n):=GL_{2}(\mathbb{C})\backslash\left\{Z=(v_{1},v_{2},\dots,v_{n})\in\mathrm{Mat}_{2\times n}(\mathbb{C})\;\middle|\;\mathrm{rank}{Z}=2\right\},$$

where $v_{i}=(z_{1,i},z_{2,i})^{T}$ ($i=1,\ldots,n$). In the next section, we introduce an identification of a frieze with a $2\times n$ matrix $Z=(v_{1},\dots,v_{n})$ [14]. This formulation enables us to analyze the symmetries of the frieze as geometric transformations of the vector sequence $\{v_{i}\mid i=1,\ldots,n\}$ induced by the action of the symmetric group $\mathfrak{S}_{n}$. In this paper, we provide an explicit description of these induced transformations. If $n$ is odd, the entire symmetric group $\mathfrak{S}_{n}$ acts on the frieze; if $n$ is even, the dihedral group $\mathcal{D}_{n}$ ($\subset\mathfrak{S}_{n}$) acts on it.

This paper is organized as follows. Section 2 establishes the algebraic foundations of frieze patterns, describes their correspondence with the matrix space $\widehat{\mathcal{M}}_{n}$, and introduces the normal forms. Section 3 then investigates the induced action of the symmetric group $\mathfrak{S}_{n}$. For odd $n$, we demonstrate that the unique normal form yields a well-defined action of $\mathfrak{S}_{n}$. For even $n$, we analyze which subgroup can act.

## 2. Frieze Patterns and the Matrix Space $\widehat{\mathcal{M}}_{n}$

In this section, we establish the algebraic foundations for friezes extended to the entire planar lattice $\mathbb{Z}\times\mathbb{Z}$.

###### Definition 2 (cf. [15]).

Let $\mathbb{K}$ be a subset of the field of rational functions with complex coefficients $\mathbb{C}(X)$, and let $n\geq 4$ be an integer. An array of numbers $F=(f_{i,j})_{i,j\in\mathbb{Z}}$ ($f_{i,j}\in\mathbb{K}$) is called a frieze of order $n$ over $\mathbb{K}$ if it satisfies the global Plücker relation,

$$f_{i,j}f_{k,\ell}-f_{i,k}f_{j,\ell}+f_{i,\ell}f_{j,k}=0,$$

and the boundary conditions,

$$f_{i,i}=f_{i,i+n}=0,\quad f_{i,i+1}=f_{i+1,i+n}=1.$$

In what follows, we denote the set of all friezes of order $n$ over $\mathbb{C}(X)$ by $\mathcal{CCF}_{n}$.

###### Remark 3.

With the initial conditions in (6), Definition 2 is equivalent to the notion of a tame $\mathrm{SL}_{2}$-tiling in [15].

Several noteworthy features of this definition deserve immediate attention, particularly regarding how the global algebraic constraints recover and extend classical properties of friezes.

By specializing the indices in the global Plücker relation (5) and applying the boundary conditions (6), we obtain

$$\displaystyle k=i+1,\,\ell=j+1:\; \displaystyle f_{i,j}=-f_{j,i}\quad\text{(skew symmetry)},$$

$$\displaystyle k=i,\,\ell=i+1:\; \displaystyle f_{i,j}f_{i+1,j+1}-f_{i+1,j}f_{i,j+1}=1\quad\text{(unimodular rule)},$$

$$\displaystyle k=i+1,\,\ell=i+n:\; \displaystyle f_{i,j}=-f_{i+n,j}\quad\text{(anti-periodicity in \(i\))},$$

$$\displaystyle k=j+1,\,\ell=j+n:\; \displaystyle f_{i,j}=-f_{i,j+n}\quad\text{(anti-periodicity in \(j\))}.$$

By combining the skew symmetry (7) with the anti-periodicity (9), we arrive at the identity:

$$f_{i,j}=f_{j,i+n}.$$

This relation is called a glide symmetry, a well-known classical property of frieze patterns [12, 14].

Figure 2 illustrates the anti-periodicity (9) and glide symmetry (11) described above.

Figure 2. The extended frieze pattern of order 5.

Henceforth, we let $\mathbb{K}$ be the field of rational functions with complex coefficients $\mathbb{C}(X)$.

Let $\mathcal{M}_{n}$ be the set of $2\times n$ matrices such that all $2\times 2$ minors are non-zero:

$$\mathcal{M}_{n}:=\left\{Z=\begin{pmatrix}z_{1,1}&z_{1,2}&\cdots&z_{1,n}\\ z_{2,1}&z_{2,2}&\cdots&z_{2,n}\end{pmatrix}\;\middle|\;D_{i,j}(Z)\neq 0\text{ for }1\leq i,j\leq n\right\},$$

where

$$D_{i,j}(Z):=\det\begin{pmatrix}z_{1,i}&z_{1,j}\\ z_{2,i}&z_{2,j}\end{pmatrix}$$

for $1\leq i,j\leq n$. We omit the argument $Z$ when there is no risk of confusion. For a matrix $Z\in\mathcal{M}_{n}$ as in (12), we define the coordinate function $x_{i,j}$ by

$$x_{i,j}(Z):=z_{i,j}.$$

We define $\widehat{\mathcal{M}}_{n}$ and $\widehat{\widehat{\mathcal{M\,}}}_{n}$ as subsets of $\mathcal{M}_{n}$ as follows:

$$\displaystyle\widehat{\mathcal{M}}_{n} \displaystyle:=\left\{\begin{pmatrix}0&1&*&*&\cdots&*&1\\ -1&0&1&*&\cdots&*&*\end{pmatrix}\in\mathcal{M}_{n}\;\middle|\;D_{i,i+1}=1\text{ for }1\leq i\leq n,\text{ and }D_{1,n}=1\right\},$$

$$\displaystyle\widehat{\widehat{\mathcal{M\,}}}_{n} \displaystyle:=\{Z\in\widehat{\mathcal{M}}_{n}\mid z_{1,3}=1\}.$$

We remark that $\widehat{\widehat{\mathcal{M\,}}}_{n}\subset\widehat{\mathcal{M}}_{n}\subset\mathcal{M}_{n}$. When $n=2m$ and $c\in\mathbb{C}^{\times}$, we define a map $\eta(c):\mathcal{M}_{2m}\to\mathcal{M}_{2m}$,

$$\eta(c)(Z)=\mathrm{diag}(c,1)\cdot Z\cdot\mathrm{diag}(1,c^{-1},\ldots,1,c^{-1}).$$

For $Z\in\widehat{\mathcal{M}}_{2m}$, $z_{1,3}\neq 0$ because $D_{1,3}(Z)\neq 0$. Thus, $\eta(z_{1,3}^{-1})(Z)\in\widehat{\widehat{\mathcal{M\,}}}_{n}$. We define a map $p:\widehat{\mathcal{M}}_{2m}\rightarrow\widehat{\widehat{\mathcal{M\,}}}_{2m}$ by

$$p(Z)=\eta(z_{1,3}^{-1})(Z).$$

For $Z\in\widehat{\widehat{\mathcal{M\,}}}_{2m}$, it is clear that $p\circ\eta(c)(Z)=Z$ ($c\in\mathbb{K}^{\times}$).

We now introduce a map $\alpha$ as follows:

$$\begin{array}[]{ccccc}\alpha&:&\mathcal{CCF}_{n}&\to&\widehat{\mathcal{M}}_{n}\\ &&(f_{i,j})_{i,j\in\mathbb{Z}}&\mapsto&(f_{i,j})_{i=1,2,\,j=1,2,\dots,n}.\end{array}$$

###### Proposition 4.

The inverse map $\alpha^{-1}$ can be defined as follows:

$$(z_{i,j})_{i=1,2,j=1,2,...,n}\mapsto(f_{i,j})_{i,j\in\mathbb{Z}},$$

where

$$f_{i,j}=(-1)^{k+\ell}(z_{1,i^{\prime}}z_{2,j^{\prime}}-z_{1,j^{\prime}}z_{2,i^{\prime}}),\quad i=kn+i^{\prime},\quad j=\ell n+j^{\prime},\quad 1\leq i^{\prime},j^{\prime}\leq n.$$

###### Proof.

For $i=1$ and $1\leq j\leq n$, since $k=\ell=0$, formula (21) reduces to

$$f_{1,j}=z_{1,1}z_{2,j}-z_{1,j}z_{2,1}=z_{1,j}.$$

Similarly, for $i=2$ and $1\leq j\leq n$, we obtain $f_{2,j}=z_{2,j}$. Next, we consider the case $1\leq i,j\leq n$. By specializing the indices of the global Plücker relation (5) to $k=1$ and $\ell=2$ and invoking the normalization (6), we can express $f_{i,j}$ as a $2\times 2$ determinant:

$$f_{i,j}=\begin{vmatrix}f_{1,i}&f_{1,j}\\ f_{2,i}&f_{2,j}\end{vmatrix}=\begin{vmatrix}z_{1,i}&z_{1,j}\\ z_{2,i}&z_{2,j}\end{vmatrix}.$$

The formula (21) follows from the anti-periodicity relations (9) and (10). ∎

To relate $\mathcal{M}_{n}$ and $\widehat{\mathcal{M}}_{n}$, we consider the quotient space

$$GL_{2}(\mathbb{K})\backslash\mathcal{M}_{n}/(\mathbb{K}^{\times})^{n}$$

by the equivalence relation defined as follows: for $Z_{1},Z_{2}\in\mathcal{M}_{n}$, we say $Z_{1}\sim Z_{2}$ if and only if $Z_{1}=LZ_{2}R$ for $L\in GL_{2}(\mathbb{K})$ and $R=\mathrm{diag}(d_{1},\ldots,d_{n})$ ($d_{1},\ldots,d_{n}\in\mathbb{K}^{\times}$). We remark that this quotient space coincides with that used in the study of hypergeometric functions [8, 10].

When $n$ is even, for any matrix $Z\in\mathcal{M}_{2m}$, there exists an invariant $\mathrm{mr}(Z)$ with respect to the action of $GL_{2}(\mathbb{K})\times(\mathbb{K}^{\times})^{2m}$:

$$\mathrm{mr}(Z):=\frac{D_{2,3}D_{4,5}\cdots D_{2m-2,2m-1}D_{1,2m}}{D_{1,2}D_{3,4}\cdots D_{2m-3,2m-2}D_{2m-1,2m}}.$$

Using this invariant, we define a subset $\mathcal{M}^{\prime}_{2m}$ of $\mathcal{M}_{2m}$ as follows:

$$\mathcal{M}^{\prime}_{2m}:=\{Z\in\mathcal{M}_{2m}\mid\mathrm{mr}(Z)=1\}.$$

The following lemma is an immediate consequence of (15).

###### Lemma 5.

For every $Z\in\widehat{\mathcal{M}}_{2m}$, we have $\mathrm{mr}(Z)=1$.

We remark that $\widehat{\widehat{\mathcal{M\,}}}_{2m}\subset\widehat{\mathcal{M}}_{2m}\subset\mathcal{M}^{\prime}_{2m}$.

###### Remark 6.

When we specialize $\mathbb{K}$ to $\mathbb{C}$, the quotient space (24) can be interpreted in two different ways, depending on the order in which the quotients are taken. On the one hand, taking the quotient by $GL_{2}(\mathbb{C})$ first yields the quotient of the Grassmannian $\mathrm{Gr}(2,n)$ by the right action of $(\mathbb{C}^{\times})^{n}$. On the other hand, taking the quotient by $(\mathbb{C}^{\times})^{n}$ first yields the quotient of the configuration space of $n$ points on the complex projective line $\mathbb{P}^{1}$ by the left action of $GL_{2}(\mathbb{C})$ (cf. [2]). The quotient space $\mathcal{M}^{\prime}_{2m}/(\mathbb{C}^{\times})^{2m}$ was introduced in [13], where it is denoted by $\mathcal{C}^{+}_{2m}$. The invariant $\mathrm{mr}(Z)$ in (25) is known as the multi-ratio associated with a configuration of $2m$ points on the projective line $\mathbb{P}^{1}$. In the six-point case, this multi-ratio was studied by Bobenko et al. in their work on integrable circle patterns [4, 3].

###### Theorem 7.

Let $n\geq 4$ be an integer and $Z\in\mathcal{M}_{n}$.

- (i) For odd $n$, there exists a unique matrix $\widehat{Z}\in\widehat{\mathcal{M}}_{n}$ such that $Z\sim\widehat{Z}$.

- (ii) For even $n$, a unique matrix $\widehat{Z}\in\widehat{\widehat{\mathcal{M\,}}}_{n}$ such that $Z\sim\widehat{Z}$ exists if and only if $Z\in\mathcal{M}^{\prime}_{n}$.

We refer to this $\widehat{Z}$ as the normal form of $Z$.

###### Proof.

We fix a matrix $Z=(v_{1},v_{2},\dots,v_{n})\in\mathcal{M}_{n}$, where $v_{i}=(a_{i},b_{i})^{\top}$ ($i=1,\ldots,n$). Let $L_{1},L_{2}$ and $R$ be given by

$$\displaystyle L_{1}=\begin{pmatrix}-b_{1}&a_{1}\\ -b_{2}&a_{2}\end{pmatrix},\quad L_{2}=\mathrm{diag}(\mu_{1},\mu_{2}),\quad R=\mathrm{diag}(\lambda_{1},\dots,\lambda_{n}),$$

$$\displaystyle\mu_{1},\mu_{2},\lambda_{1},\ldots,\lambda_{n}\in\mathbb{K}^{\times},$$

Then we have

$$L_{2}L_{1}ZR=\begin{pmatrix}0&\mu_{1}\lambda_{2}D_{1,2}&\mu_{1}\lambda_{3}D_{1,3}&\cdots&\mu_{1}\lambda_{n}D_{1,n}\\ -\mu_{2}\lambda_{1}D_{1,2}&0&\mu_{2}\lambda_{3}D_{2,3}&\cdots&\mu_{2}\lambda_{n}D_{2,n}\end{pmatrix},$$

where $D_{i,j}=D_{i,j}(Z)$. For simplicity, we write $\widetilde{Z}:=L_{2}L_{1}ZR$. To satisfy the normalization conditions (15) for the first three columns of $\widehat{\mathcal{M}}_{n}$, the values of $\lambda_{1},\lambda_{2}$, and $\lambda_{3}$ are uniquely determined as $\lambda_{1}=1/(\mu_{2}D_{1,2})$, $\lambda_{2}=1/(\mu_{1}D_{1,2})$, and $\lambda_{3}=1/(\mu_{2}D_{2,3})$. Furthermore, the conditions (15) for adjacent minors,

$$\mu_{1}\mu_{2}\lambda_{i}\lambda_{i+1}(D_{1,i}D_{2,i+1}-D_{1,i+1}D_{2,i})=\mu_{1}\mu_{2}\lambda_{i}\lambda_{i+1}D_{1,2}D_{i,i+1}=1$$

allow us to recursively solve for $\lambda_{k}$. For $k=4,\dots,n$, the general form of $\lambda_{k}$ is given by:

$$\lambda_{k}=\begin{cases}\displaystyle\frac{1}{\mu_{2}}\cdot\frac{D_{3,4}D_{5,6}\cdots D_{k-2,k-1}}{D_{2,3}D_{4,5}\cdots D_{k-1,k}}&(\text{if }k\text{ is odd}),\\[15.0pt] \displaystyle\frac{1}{\mu_{1}}\cdot\frac{D_{2,3}D_{4,5}\cdots D_{k-2,k-1}}{D_{1,2}D_{3,4}\cdots D_{k-1,k}}&(\text{if }k\text{ is even}).\end{cases}$$

By substituting these values into (28), the matrix $\widetilde{Z}$ is explicitly written as:

$$\widetilde{Z}=\begin{cases}\begin{pmatrix}0&1&\displaystyle\frac{\mu_{1}D_{1,3}}{\mu_{2}D_{2,3}}&\displaystyle\frac{D_{2,3}D_{1,4}}{D_{1,2}D_{3,4}}&\cdots&\displaystyle\frac{\mu_{1}D_{3,4}D_{5,6}\cdots D_{n-2,n-1}D_{1,n}}{\mu_{2}D_{2,3}D_{4,5}\cdots D_{n-3,n-2}D_{n-1,n}}\\[12.0pt] -1&0&1&\displaystyle\frac{\mu_{2}D_{2,3}D_{2,4}}{\mu_{1}D_{1,2}D_{3,4}}&\cdots&\displaystyle\frac{D_{3,4}D_{5,6}\cdots D_{n-2,n-1}D_{2,n}}{D_{2,3}D_{4,5}\cdots D_{n-3,n-2}D_{n-1,n}}\end{pmatrix}&(\text{if }n\text{ is odd}),\\[30.0pt] \begin{pmatrix}0&1&\displaystyle\frac{\mu_{1}D_{1,3}}{\mu_{2}D_{2,3}}&\displaystyle\frac{D_{2,3}D_{1,4}}{D_{1,2}D_{3,4}}&\cdots&\mathrm{mr}(Z)\ \\[15.0pt] -1&0&1&\displaystyle\frac{\mu_{2}D_{2,3}D_{2,4}}{\mu_{1}D_{1,2}D_{3,4}}&\cdots&\displaystyle\frac{\mu_{2}D_{2,3}D_{4,5}\cdots D_{n-2,n-1}D_{2,n}}{\mu_{1}D_{1,2}D_{3,4}\cdots D_{n-3,n-2}D_{n-1,n}}\end{pmatrix}&(\text{if }n\text{ is even}),\end{cases}$$

where both cases satisfy the conditions in (15) except for the $(1,n)$-entry. If $n$ is odd, we can set

$$\frac{\mu_{1}}{\mu_{2}}=\frac{D_{2,3}D_{4,5}\cdots D_{n-3,n-2}D_{n-1,n}}{D_{3,4}D_{5,6}\cdots D_{n-2,n-1}D_{1,n}}$$

to make the $(1,n)$-entry of $\widetilde{Z}$ equal to $1$. If $n$ is even, we require the condition $\mathrm{mr}(Z)=1$, which means that $Z\in\mathcal{M}^{\prime}_{n}$. Furthermore, we set

$$\frac{\mu_{1}}{\mu_{2}}=\frac{D_{2,3}}{D_{1,3}}$$

to make the $(1,3)$-entry of $\widetilde{Z}$ equal to $1$, which means $\widetilde{Z}\in\widehat{\widehat{\mathcal{M\,}}}_{n}$.

We then address the uniqueness of the normal form. Suppose there exist two representatives $\widehat{Z}_{1},\widehat{Z}_{2}\in\widehat{\mathcal{M}}_{n}$ (resp. $\widehat{\widehat{\mathcal{M\,}}}_{n}$) such that $Z\sim\widehat{Z}_{1}\sim\widehat{Z}_{2}$. This implies $\widehat{Z}_{2}=L\widehat{Z}_{1}R$ for some $L\in GL_{2}(\mathbb{K})$ and $R=\mathrm{diag}(\lambda_{1},\dots,\lambda_{n})$. From the first and second columns of (15), we see that $L$ must be a diagonal matrix $\mathrm{diag}(1/\lambda_{2},1/\lambda_{1})$. Since $\widehat{Z}_{2}\in\widehat{\mathcal{M}}_{n}$, we obtain the following $n$ relations:

$$\displaystyle 1 \displaystyle=D_{i,i+1}(\widehat{Z}_{2})=(\lambda_{i}\lambda_{i+1}/\lambda_{1}\lambda_{2})D_{i,i+1}(\widehat{Z}_{1})=\lambda_{i}\lambda_{i+1}/\lambda_{1}\lambda_{2}\quad(1\leq i\leq n-1),$$

$$\displaystyle 1 \displaystyle=D_{1,n}(\widehat{Z}_{2})=(\lambda_{1}\lambda_{n}/\lambda_{1}\lambda_{2})D_{1,n}(\widehat{Z}_{1})=\lambda_{n}/\lambda_{2}.$$

Moreover, if $\widehat{Z}_{2}\in\widehat{\widehat{\mathcal{M\,}}}_{n}$, we obtain the following relation from the condition on the $(1,3)$-entry:

$$1=\frac{\lambda_{3}}{\lambda_{2}}.$$

The equations (34) imply the recurrence $\lambda_{i+1}=\lambda_{1}\lambda_{2}/\lambda_{i}$, which yields

$$\lambda_{1}=\lambda_{3}=\lambda_{5}=\cdots,\quad\lambda_{2}=\lambda_{4}=\lambda_{6}=\cdots.$$

If $n$ is odd, it follows from (37) that $\lambda_{n}=\lambda_{1}$. Then, by (35), we have $\lambda_{1}=\lambda_{2}=\dots=\lambda_{n}$. On the other hand, if $\widehat{Z}_{2}\in\widehat{\widehat{\mathcal{M\,}}}_{n}$, then (36) yields $\lambda_{2}=\lambda_{3}$, and again by (37), we obtain $\lambda_{1}=\lambda_{2}=\dots=\lambda_{n}$. Therefore, in either case, $L$ and $R$ can be expressed as $L=(1/\lambda)I$ and $R=\lambda I$ for some $\lambda\in\mathbb{K}^{\times}$, which implies $\widehat{Z}_{2}=L\widehat{Z}_{1}R=\widehat{Z}_{1}$. ∎

Let $\varphi_{\text{odd}}:\mathcal{M}_{2m+1}\rightarrow\widehat{\mathcal{M}}_{2m+1}$ (resp. $\varphi_{\text{even}}:\mathcal{M}^{\prime}_{2m}\rightarrow\widehat{\mathcal{M}}_{2m}$) be the map that assigns $Z\in\mathcal{M}_{2m+1}$ (resp. $\mathcal{M}_{2m}^{\prime}$) to its normal form in the sense of Theorem 7. More explicitly, for $Z\in\mathcal{M}_{2m+1}$, we can write

$$\displaystyle\varphi_{\text{odd}}(Z):=\begin{pmatrix}0&1&\displaystyle\widehat{z}_{1,3}&\widehat{z}_{1,4}&\cdots&\displaystyle\widehat{z}_{1,2m}&1\\[0.0pt] -1&0&1&\widehat{z}_{2,4}&\cdots&\widehat{z}_{2,2m}&\widehat{z}_{2,2m+1}\end{pmatrix},$$

$$\displaystyle\widehat{z}_{1,k}=\begin{cases}\displaystyle\frac{D_{k+1,k+2}D_{k+3,k+4}\cdots D_{2m,2m+1}D_{1,k}}{D_{k,k+1}D_{k+2,k+3}\cdots D_{2m-1,2m}D_{1,2m+1}}&(\text{if }k\text{ is odd}),\\[15.0pt] \displaystyle\frac{D_{2,3}D_{4,5}\cdots D_{k-2,k-1}D_{1,k}}{D_{1,2}D_{3,4}\cdots D_{k-3,k-2}D_{k-1,k}}&(\text{if }k\text{ is even}),\end{cases}$$

$$\displaystyle\widehat{z}_{2,k}=\begin{cases}\displaystyle\frac{D_{3,4}D_{5,6}\cdots D_{k-2,k-1}D_{2,k}}{D_{2,3}D_{4,5}\cdots D_{k-3,k-2}D_{k-1,k}}&(\text{if }k\text{ is odd}),\\[15.0pt] \displaystyle\frac{D_{k+1,k+2}D_{k+3,k+4}\cdots D_{2m-1,2m}D_{1,2m+1}D_{2,k}}{D_{k,k+1}D_{k+2,k+3}\cdots D_{2m-2,2m-2}D_{2m,2m+1}D_{1,2}}&(\text{if }k\text{ is even}),\end{cases}$$

and for $Z^{\prime}\in\mathcal{M}^{\prime}_{2m}$,

$$\displaystyle\varphi_{\text{even}}(Z^{\prime}):=\begin{pmatrix}0&1&1&\widehat{w}_{1,4}&\cdots&\widehat{w}_{1,2m-1}&1\ \\[0.0pt] -1&0&1&\widehat{w}_{2,4}&\cdots&\widehat{w}_{2,2m-1}&\widehat{w}_{2,2m}\end{pmatrix},$$

$$\displaystyle\widehat{w}_{1,k}=\begin{cases}\displaystyle\frac{D_{3,4}D_{4,5}\cdots D_{k-2,k-1}D_{1,k}}{D_{1,3}D_{4,5}\cdots D_{k-3,k-2}D_{k-1,k}}&(\text{if }k\text{ is odd}),\\[15.0pt] \displaystyle\frac{D_{2,3}D_{4,5}\cdots D_{k-2,k-1}D_{1,k}}{D_{1,2}D_{3,4}\cdots D_{k-3,k-2}D_{k-1,k}}&(\text{if }k\text{ is even}),\end{cases}$$

$$\displaystyle\widehat{w}_{2,k}=\begin{cases}\displaystyle\frac{D_{3,4}D_{5,6}\cdots D_{k-2,k-1}D_{2,k}}{D_{2,3}D_{4,5}\cdots D_{k-3,k-2}D_{k-1,k}}&(\text{if }k\text{ is odd}),\\[15.0pt] \displaystyle\frac{D_{1,3}D_{4,5}\cdots D_{k-2,k-1}D_{2,k}}{D_{1,2}D_{3,4}\cdots D_{k-3,k-2}D_{k-1,k}}&(\text{if }k\text{ is even}).\end{cases}$$

###### Remark 8.

A formula similar to the expressions for $\widehat{z}_{1,k}$ and $\widehat{z}_{2,k}$ in (38) has also appeared in the study of string theory (see [9], (2.10)).

## 3. Action of the symmetric group

Based on Theorem 7, the map $\varphi_{\text{odd}}:\mathcal{M}_{2m+1}\to\widehat{\mathcal{M}}_{2m+1}$, which assigns each matrix $Z$ to its unique normal form $\widehat{Z}$, is well-defined. For $\sigma\in\mathfrak{S}_{2m+1}$, define $\rho({\sigma}):\widehat{\mathcal{M}}_{2m+1}\to\widehat{\mathcal{M}}_{2m+1}$ as

$$\rho(\sigma)(Z)=\varphi_{\text{odd}}(ZP_{\sigma}),$$

where $P_{\sigma}$ is the permutation matrix corresponding to $\sigma$. We define a map $\check{\rho}(\sigma):\mathcal{CCF}_{2m+1}\rightarrow\mathcal{CCF}_{2m+1}$ as

$$\check{\rho}(\sigma):=\alpha^{-1}\circ\rho(\sigma)\circ\alpha.$$

This action yields a representation of the symmetric group on $\mathcal{CCF}_{2m+1}$.

In what follows, let $\sigma_{ij}$ denote the transposition $(i,j)$ for $i,j=1,\dots,2m+1$.

###### Example 9.

As an example, we consider the following $F\in\mathcal{CCF}_{5}$:

$$\begin{array}[]{c@{}ccc@{}c}&\vdots&\vdots&&\\ F\;=\;\cdots&\begin{array}[]{ccccc}0&1&x&y&1\\ -1&0&1&\frac{1+y}{x}&\frac{1+x+y}{xy}\\ -x&-1&0&1&\frac{1+x}{y}\\ -y&-\frac{1+y}{x}&-1&0&1\\ -1&-\frac{1+x+y}{xy}&-\frac{1+x}{y}&-1&0\end{array}&\begin{array}[]{ccccc}0&-1&-x&-y&-1\\ 1&0&-1&-\frac{1+y}{x}&-\frac{1+x+y}{xy}\\ x&1&0&-1&-\frac{1+x}{y}\\ y&\frac{1+y}{x}&1&0&-1\\ 1&\frac{1+x+y}{xy}&\frac{1+x}{y}&1&0\end{array}&\cdots\\ &\vdots&\vdots&\end{array}$$

For simplicity, only the upper triangular part of the first $5\times 5$ block of $\check{\rho}(\sigma).F$ is shown below:

$$\displaystyle\check{\rho}(\sigma_{12}).F \displaystyle=\begin{pmatrix}0&1&\frac{xy}{1+x+y}&-(1+y)&1\\ &0&1&\frac{-(1+x+y)}{x}&\frac{1}{x}\\ &&0&1&\frac{-(1+x)}{1+x+y}\\ &&&0&1\\ &&&&0\end{pmatrix},$$

$$\displaystyle\check{\rho}(\sigma_{23}).F \displaystyle=\begin{pmatrix}0&1&\frac{x}{1+y}&\frac{-y}{1+y}&1\\ &0&1&\frac{1}{x}&\frac{-(1+x)(1+y)}{xy}\\ &&0&1&\frac{-(1+x+y)}{y}\\ &&&0&1\\ &&&&0\end{pmatrix},$$

$$\displaystyle\check{\rho}(\sigma_{34}).F \displaystyle=\begin{pmatrix}0&1&-(1+x)&-(1+y)&1\\ &0&1&\frac{y}{1+x}&\frac{-(1+x+y)}{(1+x)(1+y)}\\ &&0&1&\frac{x}{1+y}\\ &&&0&1\\ &&&&0\end{pmatrix},$$

$$\displaystyle\check{\rho}(\sigma_{45}).F \displaystyle=\begin{pmatrix}0&1&\frac{-x}{1+x}&\frac{y}{1+x}&1\\ &0&1&\frac{-(1+x+y)}{x}&\frac{-(1+x)(1+y)}{xy}\\ &&0&1&\frac{1}{y}\\ &&&0&1\\ &&&&0\end{pmatrix}.$$

In the case of $\varphi_{\text{even}}:\mathcal{M}^{\prime}_{2m}\rightarrow\widehat{\widehat{\mathcal{M}\,}}_{2m}$, the action (40) does not work in general; even if $\mathrm{mr}(Z^{\prime})=1$ (i.e. $Z^{\prime}\in\mathcal{M}^{\prime}_{2m}$), the condition $\mathrm{mr}(Z^{\prime}P_{\sigma})=1$ need not hold for every $\sigma\in\mathfrak{S}_{2m}$.

Define $r$ and $t$ as follows:

$$r=\sigma_{1,2m}\sigma_{1,2m-1}\cdots\sigma_{12},\quad t=\sigma_{2,2m}\sigma_{3,2m-1}\cdots\sigma_{m,m+2}.$$

They generate the dihedral group $\mathcal{D}_{2m}\subset\mathfrak{S}_{2m}$. By the definition of the multi-ratio (25), if $\mathrm{mr}(Z^{\prime})=1$, then

$$\mathrm{mr}(Z^{\prime}P_{r})=\mathrm{mr}(Z^{\prime}P_{t})=1.$$

Thus we can define the action of $r,t$ on $\widehat{\widehat{\mathcal{M}\,}}_{2m}$:

$$\rho(r)(Z^{\prime})=\varphi_{\text{even}}(Z^{\prime}P_{r}),\quad\rho(t)(Z^{\prime})=\varphi_{\text{even}}(Z^{\prime}P_{t}),\quad Z^{\prime}\in\widehat{\widehat{\mathcal{M}\,}}_{2m}.$$

For an element $\sigma$ of the dihedral group $\mathcal{D}_{2m}$ and a parameter $c\in\mathbb{K}^{\times}$, we define the map $\rho(\sigma,c)\colon\widehat{\mathcal{M}}_{2m}\to\widehat{\mathcal{M}}_{2m}$ as follows:

$$\rho(\sigma,c):=\eta(c)\circ\rho(\sigma)\circ p.$$

###### Proposition 10.

For any parameters $c_{1},\dots,c_{2m}\in\mathbb{K}^{\times}$ and $Z\in\widehat{\mathcal{M}}_{2m}$, the following relations hold:

$$\displaystyle\rho(r,c_{2m})\cdots\rho(r,c_{1})(Z)=\eta\biggl(\frac{c_{2m}}{x_{1,3}(Z)}\biggr)(Z),$$

$$\displaystyle\rho(t,c_{2})\rho(t,c_{1})(Z)=\eta\biggl(\frac{c_{2}}{x_{1,3}(Z)}\biggr)(Z),$$

$$\displaystyle\rho(r,c_{4})\rho(t,c_{3})\rho(r,c_{2})\rho(t,c_{1})(Z)=\eta\biggl(\frac{c_{4}}{x_{1,3}(Z)}\biggr)(Z).$$

Let $i\colon\widehat{\widehat{\mathcal{M}\,}}_{2m}\hookrightarrow\widehat{\mathcal{M}}_{2m}$ be the natural inclusion map defined by $i(Z)=Z$. We define an equivalence relation on $\widehat{\mathcal{M}}_{2m}$ as follows: for $Z_{1},Z_{2}\in\widehat{\mathcal{M}}_{2m}$, $Z_{1}\sim_{\text{mat}}Z_{2}$ if and only if there exists $c\in\mathbb{K}^{\times}$ such that $\eta(c)(Z_{1})=Z_{2}$. We introduce the quotient space $\widehat{\widehat{\mathcal{M}\,}}_{2m}/\sim_{\text{mat}}$ and a projection map $\pi:\widehat{\mathcal{M}^{\prime}}_{2m}\rightarrow\widehat{\widehat{\mathcal{M}\,}}_{2m}/\sim_{\text{mat}}$. The following diagram illustrates these maps:

It follows that $\widehat{\mathcal{M}}_{2m}/\sim_{\text{mat}}\ \cong\widehat{\widehat{\mathcal{M}\,}}_{2m}$. The action of $\rho(\sigma,c)$ on $\widehat{\mathcal{M}}_{2m}/\sim_{\text{mat}}$ is independent of $c\in\mathbb{K}^{\times}$. It follows that $\rho(\sigma,c)$ induces a representation of $\mathcal{D}_{2m}$ on $\widehat{\mathcal{M}}_{2m}/\sim_{\text{mat}}$.

For $m=3$, the set $\mathcal{CCF}_{6}$ exhibits enhanced symmetry associated with the Weyl group $W(B_{3})$ ($\simeq W(C_{3})$):

$$\mathcal{D}_{6}\subset W(B_{3})\subset\mathfrak{S}_{6}.$$

We define

$$g_{1}=\sigma_{14},\quad g_{2}=\sigma_{16}\sigma_{34},\quad g_{3}=\sigma_{26}\sigma_{35}=t,$$

which satisfy

$$g_{i}^{2}=\textrm{id}\;(i=1,2,3),\quad(g_{1}g_{3})^{2}=(g_{1}g_{2})^{3}=(g_{2}g_{3})^{4}=\textrm{id},\quad r=g_{2}g_{1}g_{2}g_{3}g_{2},$$

and hence $g_{1}$, $g_{2}$, and $g_{3}$ generate $W(B_{3})$.

###### Proposition 11 (Affolter, George and Ramassamy[1], Lemma 4.2).

Let $Z$ be a matrix in $\mathcal{M}^{\prime}_{6}$. For every permutation $\sigma$ in $\mathfrak{S}_{6}$ such that

$$\sigma(i+3)\equiv\sigma(i)+3\mod 6\quad(1\leq i\leq 6),$$

we have $\mathrm{mr}(ZP_{\sigma})=1$, i.e. $ZP_{\sigma}\in\mathcal{M}^{\prime}_{6}$.

###### Remark 12.

An equivalent discussion can also be found in Proposition 2.1 of [3].

Since $g_{1},g_{2}$, and $g_{3}$ in (51) satisfy the condition (53), Proposition 11 implies that $\mathrm{mr}(ZP_{g})=1$ holds for all $Z\in\mathcal{M}^{\prime}_{2m}$ and $g\in W(B_{3})$. Therefore, for $m=3$, the Weyl group $W(B_{3})$, which is larger than the dihedral group $\mathcal{D}_{6}$, acts on $\widehat{\mathcal{M}}_{6}/\sim_{\text{mat}}\ \cong\widehat{\widehat{\mathcal{M}\,}}_{6}$.

###### Conjecture 13.

If $m\neq 3$, the symmetry group of $\widehat{\widehat{\mathcal{M}\,}}_{2m}$ coincides with the dihedral group $\mathcal{D}_{2m}$.

Using the computer algebra systems SageMath, Maxima, and GAP, we have verified that Conjecture 13 holds for $m=2,4,5$, and $6$.

In what follows, we define the map $\check{\rho}(\sigma,c):\mathcal{CCF}_{2m}\to\mathcal{CCF}_{2m}$ by

$$\check{\rho}(\sigma,c):=\alpha^{-1}\circ\rho(\sigma,c)\circ\alpha.$$

The construction of $\check{\rho}$ can be summarized as follows:

###### Example 14.

As an example, we consider the following $F\in\mathcal{CCF}_{6}$:

$$\displaystyle\begin{array}[]{c@{}cc}&\vdots&\\ F\;=\;\cdots&\begin{array}[]{cccccc}0&1&x&y&z&1\\ -1&0&1&\frac{1+y}{x}&\frac{x+z+yz}{xy}&\frac{(x+z)(1+y)}{xyz}\\ -x&-1&0&1&\frac{x+z}{y}&\frac{x+xy+z}{yz}\\ -y&-\frac{1+y}{x}&-1&0&1&\frac{1+y}{z}\\ -z&-\frac{x+z+yz}{xy}&-\frac{x+z}{y}&-1&0&1\\ -1&-\frac{(x+z)(1+y)}{xyz}&-\frac{x+z+xy}{yz}&-\frac{1+y}{z}&-1&0\end{array}&\cdots\\ &\vdots&\end{array}$$

For simplicity, only the upper triangular part of the first $6\times 6$ block of $\check{\rho}(\sigma).F$ is shown below:

$$\displaystyle\check{\rho}(r,c).F \displaystyle=\begin{pmatrix}0&1&\frac{c(1+y)}{x}&\frac{x+z+yz}{xy}&\frac{c(x+z)(1+y)}{xyz}&1\\ &0&1&\frac{x+z}{cy}&\frac{x+z+xy}{yz}&\frac{x}{c}\\ &&0&1&\frac{c(1+y)}{z}&y\\ &&&0&1&\frac{z}{c}\\ &&&&0&1\\ &&&&&0\end{pmatrix},$$

$$\displaystyle\check{\rho}(g_{3},c).F=\check{\rho}(t,c).F \displaystyle=\begin{pmatrix}0&1&-cz&y&-cx&1\\ &0&1&-\frac{1+y}{cz}&\frac{x+z+xy}{yz}&-\frac{(x+z)(1+y)}{cxyz}\\ &&0&1&-\frac{c(x+z)}{y}&\frac{x+z+yz}{xy}\\ &&&0&1&-\frac{1+y}{cx}\\ &&&&0&1\\ &&&&&0\end{pmatrix},$$

$$\displaystyle\check{\rho}(g_{1},c).F \displaystyle=\begin{pmatrix}0&1&-c&-\frac{y}{1+y}&-\frac{cx}{z}&1\\ &0&1&-\frac{1}{c(1+y)}&-\frac{x+z+yz}{yz}&-\frac{x+z}{cxy}\\ &&0&1&-\frac{(1+x)(1+y)}{xy}&-\frac{1+x+y}{x}\\ &&&0&1&\frac{y}{1+x}\\ &&&&0&1\\ &&&&&0\end{pmatrix},$$

$$\displaystyle\check{\rho}(g_{2},c).F \displaystyle=\begin{pmatrix}0&1&-\frac{cx}{z}&-\frac{x+z+xy}{x+z}&\frac{cxy}{(x+z)(1+y)}&1\\ &0&1&\frac{yz}{c(x+z)}&-\frac{x+z+yz}{(x+z)(1+y)}&\frac{1}{c}\\ &&0&1&\frac{cx}{(1+y)z}&-\frac{x+z}{z}\\ &&&0&1&-\frac{1+y}{c}\\ &&&&0&1\\ &&&&&0\end{pmatrix}.$$

###### Remark 15.

It is a natural direction to extend our matrix realization approach to $SL_{k}$-frieze patterns by adopting the framework introduced by Surmann [16]. Representing $SL_{k}$-frieze patterns via $k\times n$ matrices (or elements in $\mathrm{Gr}(k,n)$) provides a foundation for analyzing actions of $\mathfrak{S}_{n}$ and its subgroups. Generalizing our classification of symmetry groups to the $SL_{k}$ case remains an interesting topic for future research.

## Acknowledgments

The authors acknowledge Yasuyuki Hatsuda, Masatoshi Noumi and Yoshihisa Saito for discussions on normal forms of elements in $\widehat{\mathcal{M}}_{n}$. Thanks are also due to Rei Inoue, Takeyoshi Kogiso and Kyo Nishiyama for providing information on frieze patterns.

During the preparation of this work, the authors used OpenAI Prism to assist in the preparation and editing of this manuscript, and Google Gemini to improve the clarity and style of the English, as well as to double-check the mathematical computations and ensure accuracy. After using these tools, the authors reviewed and edited the content as needed and take full responsibility for the content of the publication.
