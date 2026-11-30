---
url: https://arxiv.org/abs/2611.33877v1
published: 2026-11-25T06:55:39+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# Parallel sums of nilpotent elements: exact realization and structured eigenvalue splitting

We prove that, over every infinite field and for $m\geq 2$, the parallel sums $N(N+C)^{-1}C$ of nilpotent $m\times m$ inputs with invertible sum are exactly the matrices of nullity at least two. Every positive split of the target nullity between the input kernels is realizable. Over $\mathbb{C}$, we determine the paired derivative image and characterize universal full matrix cancellation at nonzero residues. For analytic input paths, nilpotence is required only at the base. An adjugate identity forces the last two characteristic coefficients to be $O(\varepsilon^{2})$, yielding sharp bounds $O(|\varepsilon|^{2/3})$ at nonzero three-dimensional nilpotent residues and $O(|\varepsilon|^{1/(m-2)})$ at nilpotent residues for $m\geq 4$. At every base with residue of type $[m-1,1]$, $m\geq 4$, we prove a generic splitting law, also with fixed input sum. For $m\geq 5$, it has $m-2$ roots on the scale $|\varepsilon|^{1/(m-2)}$ and two on the scale $|\varepsilon|^{1/2}$, separating the largest-root and spectral-gap scales. A separate sharpness family keeps both inputs nilpotent and two roots zero. At the nonzero nilpotent three-dimensional boundary, a finite coefficient criterion computes the splitting orders for each exceptional affine fixed-sum direction. For each such path, the punctured spectral gap is at least $c|\varepsilon|^{3}$ near zero for some $c>0$, and the exponent is optimal over this class. Over a nonzero unital ring with $2$ invertible, we construct two $3\times 3$ matrix inputs, each of nilpotency index exactly three, with invertible sum. In the complex unital Banach case, the residue has spectrum $\{0\}\cup\tfrac{1}{2}\sigma(Q)$ for every coefficient $Q$. With the common core allowed to vary, a complex matrix is a finite-Drazin Hua output if and only if its nullity is not one.

## 1. Introduction

Let $N$ and $C$ be nilpotent elements whose sum is invertible. The map

$$\mathcal{P}(N,C)=N(N+C)^{-1}C$$

can have a much broader spectral range than either input. We call $\nu=\mathcal{P}(N,C)$ the *residue*, or *residual parallel sum*, of the pair. We ask which residues occur and how their eigenvalues split when the inputs are perturbed. The same parallel-sum expression occurs in the common-core reduction of Hua inversion, where the complementary residue controls success of the prescribed core inverse; Section 6 specifies the finite-Drazin and Banach criteria.

Theorem 3.1 answers the realization question over every infinite field: the targets in $M_{m}$ are exactly the matrices of rank at most $m-2$. It realizes every positive split of the target nullity between the input kernels. In every realizing pair, nullity two is equivalent to both inputs being regular nilpotent. The proof works in characteristic two; Remark 3.2 gives the precise obstruction over $\mathbb{F}_{2}$ in dimension three. Proposition 2.2 gives the sharp nilpotent-output index bound $m-1$ and explicit weighted-cycle witnesses.

For perturbations we work over $\mathbb{C}$. A paired path varies $(a,c)$ with invertible sum, while its equivalent raw coordinates are $(a,b)$ with $b=(a+c)^{-1}$ and output $F(a,b)=a-aba$. Only the base inputs must be nilpotent. Fixed coupling means that $a+c$ is constant; affine fixed coupling further specifies $a=N+\varepsilon X$, $c=C-\varepsilon X$. Section 4 makes these classes precise, including their distinction from paths with selected inverse coordinates. Proposition 4.1 determines the entire paired derivative image, of codimension $2\dim\ker N\dim\ker C$. The adjugate identity in Proposition 4.2 additionally makes the last two characteristic coefficients $O(\varepsilon^{2})$. The matrix coefficient in the resulting first-order trace identity has rank one at zero-primary type $[h-1,1]$ with $h\geq 3$, but rank two when $h=2$. The ordered annihilation alternative is asserted only in the former case (Proposition 4.3).

Section 5 develops the resulting splitting laws. At a nonzero nilpotent residue in dimension three, every analytic raw path has all roots $O(|\varepsilon|^{2/3})$; a first-derivative coefficient distinguishes exact $2/3$ splitting from an $O(|\varepsilon|)$ bound. The simultaneous normal form identifies the two exceptional fixed-coupling hyperplanes. For $m\geq 4$, the universal bound at a nilpotent residue is $O(|\varepsilon|^{1/(m-2)})$. Theorem 5.5 proves its generic attainment at every base of type $[m-1,1]$, also within fixed coupling. For $m\geq 5$, $m-2$ roots have that scale and the remaining two have square-root scale. Formula (37) separately proves sharpness with both inputs remaining nilpotent and two roots remaining zero. The section also treats the exact canonical cubics, the two-zero-primary refinement and the rank-two square-zero boundary under their respective hypotheses. Proposition 5.11 computes the exceptional affine fixed-coupling rates from finitely many coefficients. In this exceptional affine class, Corollary 5.12 gives the sharp cubic lower bound for the punctured gap and the sharp order bound $5/2$ when no branch is identically zero. Problem 8.1 retains the geometry of the resulting loci.

The two-thirds exponent itself is classical: Moro, Burke and Overton [11, pp. 805 and 811] discuss the type-$[2,1]$ case. Here the restrictions come from the nilpotent input map. Even affine input paths produce nonlinear output paths, whose later terms matter on the exceptional locus. The universal full matrix cancellation criterion for unrestricted paired or raw directions in Proposition 5.9 is also stronger than the scalar trace cancellation: it is equivalent to one of two ordered annihilation patterns and forces a square-zero output. Its necessary dimension bound $m\geq 3\operatorname{rank}\nu$ is attainable, while dimension four with nilpotent base inputs and square-zero rank-two output instead has generic square-root splitting.

The realization problem differs from the classical questions about sums and products of nilpotent matrices. Over a field, products of two nilpotent square matrices are precisely the singular matrices, apart from the nonzero nilpotent matrices of order two; see [6, Theorem 4] for a corrected proof. Sums of two nilpotent matrices are precisely the trace-zero matrices that are zero or nonscalar; see [4, Proposition 3]. We instead prescribe the parallel sum and require the input sum to be invertible. The cyclic characteristic-polynomial prescription used in our proof is credited at its point of use.

Parallel addition originates in the network matrix theory of Anderson and Duffin [1]. Over $\mathbb{C}$, the rank equality is the invertible-sum specialization of Tian’s formula [12, Theorem 10.8(b), pp. 85–86], which credits Rao and Mitra in the following discussion. Lemma 2.1 includes the direct kernel and image proof over an arbitrary field. The Banach spectral interpretation of generalized Drazin invertibility is due to Koliha [9, Theorems 3.1 and 4.2].

Section 6 treats coefficient algebras and Hua configurations. Theorem 6.1 gives index-three inputs over any nonzero unital ring with $2$ invertible. Its Banach specialization has spectrum $\{0\}\cup\tfrac{1}{2}\sigma(Q)$ for any prescribed coefficient $Q$, after $3\times 3$ amplification. The Volterra and diagonal examples give a quasinilpotent nonnilpotent residue and an output without a generalized Drazin inverse. These statements are not replaced by a fixed-dimensional matrix classification. The latter does yield Corollary 6.5: a finite matrix is a Hua output in the stated finite-Drazin configuration class exactly when its nullity is not one. Corollary 6.6 specifies the locus on which the zero-core candidate generically fails, although the output’s Drazin inverse always exists.

The companion [8] establishes the common-core reduction and inverse criteria. Its Examples 7.1–7.5 overlap with our scalar-core families, operator boundary instances and weighted-cycle pairs; here their required proofs support realization and splitting. Proofs of the general coefficient construction, ring/Banach scalar-shift identities and separated-cluster upper bound are included here. Section 7 compares eigenvalue rates, spectral gaps and inverse behavior. Explicit families admit a constant bounded reflexive inverse while nonzero eigenvalues tend to zero, and the scalar coefficient family exhibits discontinuous Drazin inversion. For complex matrices, the finite-dimensional form of Badea–Mbekhta’s gap formula [2, Theorem 3.2] requires the admissible inner inverses to preserve the output’s nonzero primary subspace; preservation of the common input core does not suffice. The section also gives the precise additive comparison. Section 8 isolates the remaining restricted questions. The auxiliary Appendix A treats raw square roots, critical points, analytic selection and the cover on the specified simple nonzero-spectrum base.

## 2. Kernel, image, and index restrictions

We write $S=N+C$, $\beta=S^{-1}$ and $\nu=\mathcal{P}(N,C)$. In any unital ring in which $S$ is a unit,

$$\nu=N-N\beta N=N\beta C=C\beta N=C-C\beta C.$$

For example, $N\beta C=N\beta(S-N)=N-N\beta N$ and $C\beta N=(S-N)\beta N=N-N\beta N$. The other equality follows by exchanging $N,C$. No commutation of the two inputs is assumed.

For matrices, $\ker$ and $\operatorname{im}$ refer to their actions on column vectors, and $E_{ij}$ denotes a matrix unit. For complex matrices, we use the operator norm induced by the Euclidean norm. The nilpotency index of a nilpotent element is its least positive vanishing power; in a nonzero matrix algebra, $\operatorname{ind}(0)=1$. A regular nilpotent over a field has a single Jordan block of size $m$. We specify the ground field in the algebraic realization statements; all analytic perturbation results are over $\mathbb{C}$.

###### Lemma 2.1 (Kernel, image, and rank).

Let $\mathbb{F}$ be any field and let $N,C\in M_{m}(\mathbb{F})$, with $S=N+C$ invertible. Then

$$\displaystyle\ker\nu=\ker N\oplus\ker C,\qquad\operatorname{im}\nu=\operatorname{im}N\cap\operatorname{im}C,$$

$$\displaystyle\operatorname{rank}\nu=\operatorname{rank}N+\operatorname{rank}C-m.$$

In particular, nilpotent inputs give $\operatorname{rank}\nu\leq m-2$.

Over $\mathbb{C}$, the rank identity is the specialization of [12, Theorem 10.8(b), pp. 85–86] mentioned above: the two range hypotheses there are automatic for an invertible square sum. We include the direct kernel argument and the image conclusion.

###### Proof.

Put $U=S^{-1}N$ and $V=S^{-1}C=I-U$. Then $UV=VU$ and $\nu=SUV$. If $UVx=0$, write $x=Ux+Vx$. The first summand lies in $\ker V$ and the second in $\ker U$. Moreover $\ker U\cap\ker V=\{0\}$ because $U+V=I$. Conversely both kernels are contained in $\ker(UV)$. Since $\ker U=\ker N$ and $\ker V=\ker C$, this proves the kernel and rank identities.

The two ordered expressions $\nu=N\beta C=C\beta N$ put $\operatorname{im}\nu$ in $\operatorname{im}N\cap\operatorname{im}C$. Also $\operatorname{im}N+\operatorname{im}C=\mathbb{F}^{m}$, because it contains the image of $S$. The dimension of the intersection is therefore $\operatorname{rank}N+\operatorname{rank}C-m=\operatorname{rank}\nu$, proving equality. Each nilpotent input has rank at most $m-1$, which gives the final bound. ∎

###### Proposition 2.2 (Sharp nilpotent-output index).

Let $m\geq 2$, and suppose $N,C\in M_{m}(\mathbb{C})$ are nilpotent, $N+C$ is invertible, and $\nu=\mathcal{P}(N,C)$ is nilpotent. Then $\operatorname{ind}(\nu)\leq m-1$. This bound is attained for every $m\geq 2$ by

$$N_{m}=\sum_{i=1}^{m-1}E_{i,i+1},\qquad C_{m}=E_{m1}+\sum_{i=1}^{m-2}E_{i,i+1}.$$

If $\operatorname{ind}(\nu)=m-1$, both inputs are regular nilpotents of index $m$, and $\ker\nu$ is the direct sum of their two kernel lines.

###### Proof.

By Lemma 2.1, the two nonzero input kernels have zero intersection and lie in $\ker\nu$. A nilpotent output thus has at least two Jordan blocks. Its largest block has size at most $m-1$.

Both inputs in (5) are regular nilpotents. For $N_{m}$ the chain is $e_{m}\mapsto e_{m-1}\mapsto\cdots\mapsto e_{1}\mapsto 0$; for $C_{m}$ it is $e_{m-1}\mapsto\cdots\mapsto e_{1}\mapsto e_{m}\mapsto 0$. The sum is the invertible weighted cycle

$$S_{m}e_{1}=e_{m},\qquad S_{m}e_{m}=e_{m-1},\qquad S_{m}e_{j}=2e_{j-1}\quad(2\leq j\leq m-1).$$

Its inverse acts by

$$S_{m}^{-1}e_{i}=\tfrac{1}{2}e_{i+1}\ (1\leq i\leq m-2),\qquad S_{m}^{-1}e_{m-1}=e_{m},\qquad S_{m}^{-1}e_{m}=e_{1}.$$

Consequently $N_{m}S_{m}^{-1}C_{m}$ sends $e_{j}$ to $e_{j-1}/2$ for $2\leq j\leq m-1$ and kills $e_{1},e_{m}$. Thus

$$\mathcal{P}(N_{m},C_{m})=\frac{1}{2}\sum_{i=1}^{m-2}E_{i,i+1},$$

which has index $m-1$. At $m=2$ the sums with upper limit zero are empty, $S_{2}$ is the swap, and the residue is zero of index one.

Finally, if the output index is $m-1$, its Jordan type is $[m-1,1]$, including $[1,1]$ at $m=2$. Its kernel has dimension two. The direct sum in (3) therefore consists of two lines, so each input has one Jordan block. ∎

The index bound follows from the rank bound: a nilpotent matrix of rank $r$ has largest Jordan block at most $r+1$. Proposition 2.2 also gives sharpness in every dimension and the regular-input equality case. Theorem 3.1 shows that the rank bound characterizes all complex-matrix residues in every dimension. Problem 8.3 concerns the further geometry of realizing pairs.

###### Proposition 2.3 (Square-zero inputs).

In any unital ring, if $N^{2}=0$, then $(N-NGN)^{2}=0$ for every $G$. In particular, one square-zero input in (1) forces a square-zero residue. If both $N^{2}=C^{2}=0$ and $N+C$ is a unit, then $\nu=0$.

###### Proof.

Expanding $(N-NGN)^{2}$ gives four terms, each containing $N^{2}$, so the square vanishes. Equation (2) treats either input. If both squares vanish, then $SN=CN=CS$. Multiplying $SN=CS$ on the left and right by $\beta$ gives $N\beta=\beta C$. Hence $\nu=N\beta C=\beta C^{2}=0$. ∎

## 3. Exact realization

The rank restriction is sufficient over every infinite field. We first prove this fixed-dimensional classification, keeping its weighted-cycle special case explicit. Section 6 treats the coefficient-ring construction with its separate index-three and Banach spectral conclusions.

The construction uses two of the zero-primary chains to accommodate the invertible primary part. First, a weighted cycle realizes the nilpotent target after its closing edges are divided between the two inputs. We then split the inverse of the invertible part into two cyclic units and make their inverses nilpotent by corrections of rank at most one. Joining these corrections to two chain ends preserves nilpotence of the inputs. The final ordered factorization verifies the prescribed parallel sum.

###### Theorem 3.1 (Complete realization over an infinite field).

Let $\mathbb{F}$ be an infinite field, $m\geq 2$ and $T\in M_{m}(\mathbb{F})$. There exist nilpotent matrices $N,C\in M_{m}(\mathbb{F})$ such that $N+C$ is invertible and

$$T=N(N+C)^{-1}C$$

if and only if $\operatorname{rank}T\leq m-2$. In that case one input can always be chosen regular nilpotent. More generally, every pair of positive integers $p,q$ with $p+q=\dim\ker T$ occurs as $(\dim\ker N,\dim\ker C)$ for a realizing nilpotent pair. In every realizing pair, both inputs are regular nilpotent if and only if $\dim\ker T=2$.

###### Proof.

The field-independent kernel and rank identities of Lemma 2.1 give necessity and, for every realizing pair,

$$\dim\ker T=\dim\ker N+\dim\ker C.$$

For sufficiency, the Fitting decomposition $\mathbb{F}^{m}=\ker T^{m}\oplus\operatorname{im}T^{m}$ and nilpotent Jordan form over $\mathbb{F}$ allow a simultaneous similarity putting the target in the form

$$T=J\oplus M,\qquad J=J_{n_{1}}\oplus\cdots\oplus J_{n_{j}},\qquad M\in GL_{k}(\mathbb{F}),\qquad j=\dim\ker T\geq 2.$$

Here $d=n_{1}+\cdots+n_{j}$, $d+k=m$, and the invertible part is absent when $k=0$. Let $u_{i},t_{i}\in\mathbb{F}^{d}$ be the first and last standard basis columns of the $i$th nilpotent block. Thus $Ju_{i}=0$ and $t_{i}^{T}J=0$. All transposes in this proof are ordinary bilinear transposes. Put

$$K=\sum_{i=1}^{j-1}t_{i}u_{i+1}^{T},\qquad L=t_{j}u_{1}^{T}.$$

Choose $t\in\mathbb{F}\setminus\{0,-1\}$ and set

$$n=1+t,\qquad c=1+t^{-1}.$$

These scalars satisfy

$$n,c,n+c\neq 0,\qquad n+c=nc,\qquad n^{-1}+c^{-1}=1.$$

The choice is available because $\mathbb{F}$ is infinite; it also works in characteristic two. When the characteristic is not two, one may take $t=1$ and recover $n=c=2$.

*The weighted-cycle case $k=0$.* Set

$$N=nJ+L,\qquad C=cJ+K,\qquad S=N+C=(n+c)J+K+L.$$

The matrix $C$ is strictly upper triangular. The matrix $N$ follows the directed cycle with positions $E_{i,i+1}$, $1\leq i<m$, and $E_{m1}$, but omits the $j-1\geq 1$ cut edges in $K$. Every walk of length $m$ therefore meets a missing edge, so $N^{m}=0$. In $S$, the internal nilpotent-block edges have weight $n+c$, and the cut and closing edges have weight $1$. Hence $S$ is invertible, with $\det S=(-1)^{m-1}(n+c)^{m-j}$.

For a cyclic edge with respective weights $a_{i},c_{i},s_{i}$ in $N,C,S$, the ordered product $NS^{-1}C$ has weight $a_{i}c_{i}/s_{i}$ on that edge. This is $nc/(n+c)=1$ inside each nilpotent block, $0$ at a cut, and $0$ at the closing edge. Thus $NS^{-1}C=J$. If all blocks have size one, the pair is $N=E_{m1}$ and $C=\sum_{i=1}^{m-1}E_{i,i+1}$, with zero residue. This includes the swap pair when $m=2$.

*Cyclic matrices and a rank-one correction.* Assume now $k\geq 1$. A matrix $A\in M_{k}(\mathbb{F})$ is cyclic if it has a column $v$ such that $v,Av,\ldots,A^{k-1}v$ is a basis. The cyclic characteristic-polynomial prescription is a standard rank-one perturbation mechanism; compare [10, Proposition 3] for the complex invertible case and nilpotent target used here. We include the elementary argument over the ground field.

For any cyclic column $v$, there is a row $\xi$ such that $A+v\xi$ is nilpotent. Write $\chi_{A}(z)=z^{k}+a_{1}z^{k-1}+\cdots+a_{k}$. The coefficient columns of $\operatorname{adj}(zI-A)v$, in descending powers of $z$, are

$$v,\quad(A+a_{1}I)v,\quad\ldots,\quad(A^{k-1}+a_{1}A^{k-2}+\cdots+a_{k-1}I)v.$$

For $k=1$ the list consists only of $v$. They form a triangular change of basis from $v,Av,\ldots,A^{k-1}v$. Consequently $\xi\mapsto\xi\operatorname{adj}(zI-A)v$ is an isomorphism from rows to polynomials of degree at most $k-1$. Choose $\xi$ with image $\chi_{A}(z)-z^{k}$. The rank-one determinant identity gives

$$\det(zI-A-v\xi)=\chi_{A}(z)-\xi\operatorname{adj}(zI-A)v=z^{k}.$$

This identity follows directly by multilinearity in the columns, and Cayley–Hamilton proves nilpotence. The correction may be zero when $A$ is already nilpotent; it is nonzero for the invertible matrices to which we apply it.

We next choose invertible cyclic $B_{1},B_{2}\in M_{k}(\mathbb{F})$ such that $B_{1}+B_{2}=M^{-1}$. Put $D_{0}=M^{-1}$, and let $\Delta(B)$ denote the discriminant of the characteristic polynomial of $B$, with $\Delta(B)=1$ when $k=1$. In the entries of a variable matrix $B$, the expression

$$Q(B)=\det B\,\det(D_{0}-B)\,\Delta(B)\,\Delta(D_{0}-B)$$

is a polynomial over $\mathbb{F}$. It is not the zero polynomial. Indeed, over an algebraic closure $\overline{\mathbb{F}}$, triangularize $D_{0}$ with diagonal $\mu_{1},\ldots,\mu_{k}$. In those coordinates choose $B=\operatorname{diag}(z_{1},\ldots,z_{k})$ so that the $z_{i}$ and $\mu_{i}-z_{i}$ are nonzero and each of these two lists has distinct entries. The excluded choices form finitely many proper affine hyperplanes over the infinite field $\overline{\mathbb{F}}$, so such a choice exists. Conjugating back gives a matrix at which $Q$ is nonzero. This argument is only a witness that $Q$ is a nonzero polynomial; the following choice is made over the ground field.

A nonzero polynomial over an infinite field cannot vanish at every point of that field, by induction on its number of variables. Choose $B_{2}\in M_{k}(\mathbb{F})$ with $Q(B_{2})\neq 0$, and set $B_{1}=D_{0}-B_{2}$. Both $B_{i}$, and hence both $A_{i}=B_{i}^{-1}$, have simple nonzero spectrum over $\overline{\mathbb{F}}$. They have cyclic columns over $\mathbb{F}$: for such an $A_{i}$,

$$v\longmapsto\det(v,A_{i}v,\ldots,A_{i}^{k-1}v)$$

is a polynomial over $\mathbb{F}$ which is nonzero over $\overline{\mathbb{F}}$ by the Vandermonde determinant in an eigenbasis. It therefore has a nonzero value at an $\mathbb{F}$-column. Choose such columns $c_{i}$ and rows $\xi_{i}$ for which $D_{i}=A_{i}+c_{i}\xi_{i}$ is nilpotent, for $i=1,2$. No commutation of $A_{1},A_{2}$ or $M$ is assumed.

*The input pair.* With respect to $\mathbb{F}^{d}\oplus\mathbb{F}^{k}$, define

$$N=\begin{pmatrix}nJ+L&t_{j}\xi_{1}\\ c_{1}u_{1}^{T}&A_{1}+c_{1}\xi_{1}\end{pmatrix},\qquad C=\begin{pmatrix}cJ+K&t_{1}\xi_{2}\\ c_{2}u_{2}^{T}&A_{2}+c_{2}\xi_{2}\end{pmatrix}.$$

For $N$, order the large blocks as the $j$th nilpotent block, $\mathbb{F}^{k}$, the first nilpotent block, and the remaining ones. For $C$, use the first nilpotent block, $\mathbb{F}^{k}$, and then the second through $j$th nilpotent blocks. In each case the matrix is block upper triangular with nilpotent diagonal blocks $nJ_{n_{i}}$ or $cJ_{n_{i}}$ and $D_{1}$ or $D_{2}$. Hence both inputs are nilpotent.

*Auxiliary projections and the sum.* Put $S=N+C$. Define rows and columns on $\mathbb{F}^{d}\oplus\mathbb{F}^{k}$ by

$$\ell_{i}=(t_{i}^{T},0),\qquad f_{j}=\binom{t_{j}}{c_{1}},\qquad f_{1}=\binom{t_{1}}{c_{2}},\qquad f_{i}=\binom{t_{i}}{0}\quad(1<i<j).$$

Since $j\geq 2$, the special indices $1,j$ are distinct and $\ell_{i}f_{h}=\delta_{ih}$. Thus $P_{i}=f_{i}\ell_{i}$ are pairwise orthogonal idempotents. Set $P_{0}=I-\sum_{i=1}^{j}P_{i}$. These are auxiliary projections for this construction. Define

$$G=nI_{d}\oplus A_{1}M^{-1},\qquad G^{\prime}=cI_{d}\oplus A_{2}M^{-1}.$$

Their inverses are

$$G^{-1}=n^{-1}I_{d}\oplus MB_{1},\qquad G^{\prime-1}=c^{-1}I_{d}\oplus MB_{2},\qquad G^{-1}+G^{\prime-1}=I.$$

The inverses commute because one is $I$ minus the other. Hence $G,G^{\prime}$ commute and $GG^{\prime}=G+G^{\prime}$. The terminal rows of $S$ are

$$\displaystyle\ell_{j}S \displaystyle=(u_{1}^{T},\xi_{1}), \displaystyle\ell_{1}S \displaystyle=(u_{2}^{T},\xi_{2}),$$

$$\displaystyle\ell_{i}S \displaystyle=(u_{i+1}^{T},0)\quad(1<i<j).$$

Subtracting $\sum_{i}f_{i}\ell_{i}S$ from $S$ gives

$$P_{0}S=\operatorname{diag}((n+c)J,A_{1}+A_{2})=GG^{\prime}T.$$

The top block uses $nc=n+c$, while the bottom block uses the ordered calculation

$$A_{1}M^{-1}A_{2}=A_{1}(B_{1}+B_{2})A_{2}=A_{2}+A_{1}.$$

If $Sx=0$, equation (9) and invertibility of $G,G^{\prime}$ give $Tx=0$. Thus $x=(\sum_{i}a_{i}u_{i},0)$. The terminal rows give $a_{1}=0$ and $a_{i+1}=0$ for $i<j$. Hence $x=0$, so $S$ is invertible. This establishes the needed inverse before using it.

*The ordered residue calculation.* Put $D=G^{\prime-1}$ and $E=P_{j}+DP_{0}$. Direct subtraction and equation (9) give

$$N-P_{j}S=\operatorname{diag}(nJ,A_{1})=GT=DP_{0}S.$$

Therefore $N=ES$ and $C=(I-E)S$. For every $i$, $\ell_{i}D=c^{-1}\ell_{i}$, so

$$P_{j}DP_{0}=0,\qquad P_{0}P_{j}=0,\qquad P_{0}DP_{0}=DP_{0}.$$

Consequently $E^{2}=P_{j}+D^{2}P_{0}$, and

$$E(I-E)=D(I-D)P_{0}=DG^{-1}P_{0}.$$

No commutation of $D$ with $P_{0}$ has been used. It follows that

$$NS^{-1}C=E(I-E)S=DG^{-1}P_{0}S=DG^{-1}GG^{\prime}T=T.$$

Simultaneous conjugation of the two inputs realizes the original target.

*Input Jordan types and prescribed kernel dimensions.* In the constructed coordinates,

$$\ker C=\langle u_{1}\rangle,\qquad\ker N=\langle u_{2},\ldots,u_{j}\rangle,$$

where the columns are embedded in $\mathbb{F}^{d}\oplus\mathbb{F}^{k}$ when $k>0$. For example, $C(x,y)=0$ gives $u_{2}^{T}x+\xi_{2}y=0$ and $u_{i+1}^{T}x=0$ for $1<i<j$ from its terminal rows. Its bottom equation then reduces to $A_{2}y=0$, so $y=0$; the top equation gives $Jx=0$. This leaves precisely $\langle u_{1}\rangle$. The same argument with the terminal row $(u_{1}^{T},\xi_{1})$ proves the assertion for $N$. For $k=0$ the kernels follow directly from (7). Thus $C$ is regular nilpotent. The restriction of $N$ to the first and last zero-primary blocks together with the invertible-part coordinates is nilpotent with a one-dimensional kernel, and hence is a single Jordan block. The middle blocks are unchanged, so the block lengths of $N$ are

$$n_{1}+n_{j}+k,\ n_{2},\ldots,n_{j-1}.$$

The identity $\dim\ker T=\dim\ker N+\dim\ker C$ shows that both inputs of any realizing pair are regular if and only if $\dim\ker T=2$.

Finally, let $p,q\geq 1$ with $p+q=j$. The construction above gives the split $(j-1,1)$; exchanging the inputs gives $(1,j-1)$ because the parallel sum is symmetric. If $p,q\geq 2$, divide the $j$ zero Jordan blocks into groups of $p$ and $q$ blocks and attach the invertible primary part to either group. Apply the construction to these two target summands, using kernel splits $(p-1,1)$ and $(1,q-1)$, respectively. Their direct sum realizes the original target, after a block permutation, and has input kernel dimensions $p$ and $q$. Both sums remain invertible. This proves every admissible positive split. ∎

###### Remark 3.2 (A finite-field boundary).

Infiniteness cannot simply be omitted from the theorem. Over $\mathbb{F}_{2}$, no nonzero nilpotent rank-one matrix in $M_{3}(\mathbb{F}_{2})$ is a parallel sum of nilpotent inputs with invertible sum. The incidence and normal-form reduction used here works over any field $\mathbb{F}$. Let $N,C\in M_{3}(\mathbb{F})$ be nilpotent with invertible sum and nonzero nilpotent residue $\nu=\mathcal{P}(N,C)$. By Lemma 2.1, both inputs are regular nilpotent and $\operatorname{rank}\nu=1$, so $\nu^{2}=0$. Let $K_{N},K_{C}$ be their kernel lines and $W_{N},W_{C}$ their image planes. Each kernel line lies in its own image plane, and

$$\ker\nu=K_{N}\oplus K_{C},\qquad\operatorname{im}\nu=W_{N}\cap W_{C}\subseteq\ker\nu.$$

The planes are distinct because $N+C$ is invertible. Exactly one cross-incidence $K_{N}\subseteq W_{C}$ or $K_{C}\subseteq W_{N}$ holds. Indeed, if both held the planes would both equal $K_{N}\oplus K_{C}$. If neither held, a vector in their intersection written as the sum of a vector in $K_{N}$ and one in $K_{C}$ would have both components zero, contradicting $\operatorname{rank}\nu=1$.

After exchanging the inputs, assume $K_{N}\subseteq W_{C}$. Then $W_{C}=K_{N}\oplus K_{C}$ and $K_{C}\nsubseteq W_{N}$. Thus $W_{N}\cap W_{C}=K_{N}$, so $\operatorname{im}\nu=K_{N}$; the exchanged case gives $\operatorname{im}\nu=K_{C}$. Put $N=J_{3}$. A generator of $K_{C}$ has nonzero third coordinate, so an invertible polynomial in $J_{3}$ sends $e_{3}$ to that generator. Changing basis by this polynomial keeps $N=J_{3}$ and makes $K_{C}=\langle e_{3}\rangle$; it also gives $W_{C}=\langle e_{1},e_{3}\rangle$. The zero third column, zero second row and zero trace of $C$ therefore give

$$C=uE_{12}+vE_{31}+wE_{32}.$$

Rank two forces $uv\neq 0$, and invertibility of $N+C$ forces $v(1+u)\neq 0$. Over $\mathbb{F}_{2}$ this is impossible, since $u\neq 0$ implies $u=1$. Thus, for example, the rank-one target $E_{12}$ is not realizable over $\mathbb{F}_{2}$. This obstruction does not classify the other finite fields.

We return to complex matrices in the examples that follow.

###### Example 3.3 (A nonnilpotent target).

The matrices

$$N=\frac{1}{6}\begin{pmatrix}0&0&0&0\\ 6&0&-1&4\\ 6&0&2&4\\ 6&0&-1&-2\end{pmatrix},\qquad C=\frac{1}{6}\begin{pmatrix}0&6&4&-1\\ 0&0&0&0\\ 0&6&-2&-1\\ 0&6&4&2\end{pmatrix}$$

satisfy $N^{4}=C^{4}=0$, $\det(N+C)=-1/4$, and

$$\mathcal{P}(N,C)=\operatorname{diag}(0,0,1,1).$$

These identities follow by direct multiplication. The target has rank two and an invertible primary part with a repeated eigenvalue.

Direct sums preserve realization. If $N_{i},C_{i}$ are nilpotent and $N_{i}+C_{i}$ is invertible for $i=1,2$, then

$$\mathcal{P}(N_{1}\oplus N_{2},C_{1}\oplus C_{2})=\mathcal{P}(N_{1},C_{1})\oplus\mathcal{P}(N_{2},C_{2}),$$

because the inverse of the direct sum is the direct sum of the inverses. The realizable nilpotent targets in dimension four have types $[3,1]$, $[2,2]$, $[2,1,1]$ and $[1,1,1,1]$. Proposition 2.2 and Example 5.10 give concrete realizations of the first two. Another realization of $[2,1,1]$ is

$$N=E_{12}+E_{23}+E_{34},\qquad C=E_{41}+E_{24}.$$

Here $N$ has index four, while $C^{2}=E_{21}\neq 0$ and $C^{3}=0$. Their sum has determinant $-1$, and

$$(N+C)^{-1}=\begin{pmatrix}0&0&0&1\\ 1&0&0&0\\ 0&1&-1&0\\ 0&0&1&0\end{pmatrix},\qquad\mathcal{P}(N,C)=E_{24}.$$

The zero residue in dimension four is also obtained from two copies of the pair $E_{12},E_{21}\in M_{2}(\mathbb{C})$, whose sum is invertible and whose residue is zero by Proposition 2.3.

## 4. Differential structure and characteristic coefficients

Throughout the matrix perturbation discussion, paths are analytic in a complex parameter near zero. A *paired-input path* consists of $A_{\varepsilon},C_{\varepsilon}$ with invertible sum. Its equivalent *raw coordinates* are

$$a_{\varepsilon}=A_{\varepsilon},\qquad b_{\varepsilon}=(A_{\varepsilon}+C_{\varepsilon})^{-1},\qquad T_{\varepsilon}=a_{\varepsilon}-a_{\varepsilon}b_{\varepsilon}a_{\varepsilon}.$$

At a base $(A_{0},C_{0})=(N,C)$, write $S=N+C$, $\beta=S^{-1}$ and $\nu=N\beta C$. If $X=A^{\prime}_{0}$, $Z=C^{\prime}_{0}$ and $Y=b^{\prime}_{0}$, then

$$Z=-SYS-X,\qquad Y=-\beta(X+Z)\beta.$$

Thus arbitrary raw first derivatives $(X,Y)$ are equivalent to arbitrary paired first derivatives $(X,Z)$. Nilpotence assumptions below concern the base inputs; nearby inputs need not remain nilpotent.

The following restrictions and choices of extra data can overlap.

| Restriction or extra data | Requirement |
|---|---|
| Fixed coupling | $b_{\varepsilon}=\beta$, equivalently $A_{\varepsilon}+C_{\varepsilon}=S$; the inputs need not be affine. |
| Affine fixed coupling | $A_{\varepsilon}=N+\varepsilon X$, $C_{\varepsilon}=C-\varepsilon X$; the base and $X$ determine the whole output path. |
| Nilpotent preservation | Both inputs remain nilpotent along the path. |
| Augmented outer data | Selected commuting outer inverses $a^{\prime}_{\varepsilon},c^{\prime}_{\varepsilon}$ are added, as in Section 6. |
| Finite-Drazin Hua lift | The augmented data also satisfy the nilpotent input-remainder and intertwining conditions of Section 6. |

A raw path need not admit a continuous finite-Drazin Hua lift through prescribed limiting inverse data. The commuting outer-inverse equations alone are weaker; Example 5.6 gives an analytic outer-data lift but no continuous finite-Drazin lift through the same limiting inverse data. We use $w^{T}$ for an ordinary transpose, so all vector pairings below are bilinear, not Hermitian.

###### Proposition 4.1 (The paired derivative and its image).

Let $N,C\in M_{m}(\mathbb{C})$, assume $S=N+C$ is invertible, and put $\beta=S^{-1}$ and $\nu=N\beta C$. Nilpotence is not assumed. For arbitrary paired directions $X,Z$, the output derivative is

$$L(X,Z):=D\mathcal{P}_{(N,C)}[X,Z]=C\beta X\beta C+N\beta Z\beta N.$$

Write $K_{N}=\ker N$, $K_{C}=\ker C$, and let $L_{N}=\{\ell:\ell N=0\}$ and $L_{C}=\{\ell:\ell C=0\}$ be the left nullspaces, consisting of row vectors. With respect to the bilinear trace pairing $\langle G,H\rangle=\operatorname{tr}(GH)$,

$$(\operatorname{im}L)^{\perp}=\{G:NGN=0=CGC\}=(K_{N}\otimes L_{C})\oplus(K_{C}\otimes L_{N}).$$

Here $k\otimes\ell$ denotes the matrix $k\ell$. Equivalently,

$$\operatorname{im}L=\{H:\ell_{C}Hk_{N}=0,\ \ell_{N}Hk_{C}=0\text{ for all }k_{N},k_{C},\ell_{N},\ell_{C}\},$$

where the four vectors belong to their indicated nullspaces. If $p=\dim K_{N}$ and $q=\dim K_{C}$, then

$$\operatorname{codim}\operatorname{im}L=2pq.$$

For $H=L(X,Z)$ the two remaining kernel pairings satisfy

$$\ell_{N}Hk_{N}=\ell_{N}Xk_{N},\qquad\ell_{C}Hk_{C}=\ell_{C}Zk_{C}.$$

Finally, a nonzero rank-one matrix $G\in(\operatorname{im}L)^{\perp}$ satisfies exactly one of

$$NG=0=GC,\qquad CG=0=GN.$$

###### Proof.

The product rule gives

$$L(X,Z)=X\beta C+N\beta Z-N\beta(X+Z)\beta C.$$

Using $I-N\beta=C\beta$ and $I-\beta C=\beta N$ gives (13) in the displayed order. Trace cyclicity then gives

$$\operatorname{tr}(GL(X,Z))=\operatorname{tr}(X\beta CGC\beta)+\operatorname{tr}(Z\beta NGN\beta).$$

The trace pairing is nondegenerate, so its vanishing for every $X,Z$ is equivalent to $CGC=NGN=0$.

Let $I_{0}=\operatorname{im}N\cap\operatorname{im}C=\operatorname{im}\nu$, using Lemma 2.1. Since $S$ is invertible, $\operatorname{im}N+\operatorname{im}C=\mathbb{C}^{m}$ and $K_{N}\cap K_{C}=0$. A matrix in the annihilator maps $\operatorname{im}N$ into $K_{N}$ and $\operatorname{im}C$ into $K_{C}$, and hence vanishes on $I_{0}$. Conversely, such maps are free on complements of $I_{0}$ in $\operatorname{im}N$ and $\operatorname{im}C$. Those complements have dimensions $q$ and $p$, respectively, by (4). The annihilator therefore has dimension $pq+qp$.

Each of the two tensor spaces in (14) lies in the annihilator. Their intersection is zero because their images lie in the disjoint spaces $K_{N},K_{C}$, and their dimensions are both $pq$. This proves (14); nondegeneracy of the trace pairing gives (15) and (16). For (17), use $\ell_{N}C\beta=\ell_{N}$, $\beta Ck_{N}=k_{N}$ and their exchanged identities in (13).

The row spaces $L_{N},L_{C}$ also intersect only at zero, since a row annihilating $N$ and $C$ annihilates $S$. Relative to bases adapted to these independent row and column spaces, the two summands in (14) occupy disjoint diagonal blocks. Their ranks add. A rank-one element therefore belongs to exactly one summand, giving the ordered alternatives. ∎

The image in (15) concerns unrestricted paired first derivatives, equivalently unrestricted raw derivatives by (12). Restricting to fixed coupling gives $Z=-X$; requiring nearby inputs to remain nilpotent imposes further conditions. No choice of augmented inverse data is made here. The next identity supplies additional information of order two along analytic paths through nilpotent inputs.

###### Proposition 4.2 (Adjugates and the last two characteristic coefficients).

Let $A,C\in M_{m}(\mathcal{R})$, where $\mathcal{R}$ is a commutative unital ring, $m\geq 2$, and $S=A+C$ is invertible. For $T=AS^{-1}C$,

$$\operatorname{adj}T=\frac{\det A\,\operatorname{adj}C+\det C\,\operatorname{adj}A}{\det S}.$$

Now let $A_{\varepsilon},C_{\varepsilon}\in M_{m}(\mathbb{C})$ be analytic paths through nilpotent matrices $N,C$ with invertible sum, and put $T_{\varepsilon}=A_{\varepsilon}(A_{\varepsilon}+C_{\varepsilon})^{-1}C_{\varepsilon}$. Its last two characteristic coefficients, up to their signs, satisfy

$$\operatorname{tr}(\operatorname{adj}T_{\varepsilon})=O(\varepsilon^{2}),\qquad\det T_{\varepsilon}=O(\varepsilon^{2}).$$

Write $\chi_{\nu}(z)=z^{2}p_{\nu}(z)$ for $\nu=T_{0}$; this factorization exists by Lemma 2.1. For $H=T^{\prime}_{0}$,

$$\operatorname{tr}\bigl(p_{\nu}(\nu)H\bigr)=0.$$

In particular, if $\nu$ is nilpotent, then

$$\operatorname{tr}(\nu^{m-2}H)=0.$$

These identities apply to every raw direction: with $\beta=(N+C)^{-1}$,

$$H=H(X,Y):=X-X\beta N-N\beta X-NYN,\qquad X,Y\in M_{m}(\mathbb{C}).$$

###### Proof.

Adjugation reverses products and $\operatorname{adj}(S^{-1})=(\det S)^{-1}S$. Hence

$$\operatorname{adj}T=\frac{1}{\det S}\operatorname{adj}C\,(A+C)\,\operatorname{adj}A=\frac{\det A\,\operatorname{adj}C+\det C\,\operatorname{adj}A}{\det S},$$

using $A\operatorname{adj}A=(\det A)I$ and $\operatorname{adj}C\,C=(\det C)I$ in the displayed order. Only $S$ is inverted.

For an $m\times m$ matrix $M$, the coefficient of $\lambda$ in $\det(\lambda I-M)$ is $(-1)^{m-1}\operatorname{tr}(\operatorname{adj}M)$. Since $N,C$ are nilpotent and $m\geq 2$, their determinants and adjugate traces vanish. Each term in the trace of the numerator of (18) is therefore a product of two analytic functions vanishing at zero. Its denominator is nonzero there. Also

$$\det T_{\varepsilon}=\frac{\det A_{\varepsilon}\det C_{\varepsilon}}{\det(A_{\varepsilon}+C_{\varepsilon})}.$$

This proves (19).

Comparing coefficients in $(zI-\nu)\operatorname{adj}(zI-\nu)=\chi_{\nu}(z)I$ shows that the coefficient of $z$ in $\operatorname{adj}(zI-\nu)$ is $p_{\nu}(\nu)$. The derivative of $\chi_{T_{\varepsilon}}(z)$ at zero parameter is $-\operatorname{tr}(\operatorname{adj}(zI-\nu)H)$. Its coefficient of $z$ vanishes by (19), proving (20). If $\nu$ is nilpotent, $p_{\nu}(z)=z^{m-2}$, which gives (21). Finally $C_{\varepsilon}=b_{\varepsilon}^{-1}-a_{\varepsilon}$ turns the parallel sum into the raw Hua output and gives the derivative (22). Every $X,Y$ occurs along $a_{\varepsilon}=N+\varepsilon X$, $b_{\varepsilon}=\beta+\varepsilon Y$, with the latter invertible near zero. ∎

###### Proposition 4.3 (The informative zero-primary types).

Let $N,C\in M_{m}(\mathbb{C})$ be nilpotent, $m\geq 2$, with $N+C$ invertible, and put $\nu=N(N+C)^{-1}C$. Write $\chi_{\nu}(z)=z^{h}r(z)$, $r(0)\neq 0$, and $p_{\nu}(z)=z^{h-2}r(z)$. Then $p_{\nu}(\nu)\neq 0$ exactly when the zero-primary Jordan partition of $\nu$ is $[h-1,1]$. When this partition occurs and $h\geq 3$, $p_{\nu}(\nu)$ has rank one and exactly one of

$$Np_{\nu}(\nu)=0=p_{\nu}(\nu)C,\qquad Cp_{\nu}(\nu)=0=p_{\nu}(\nu)N$$

holds. If $h=2$, it is $r(0)$ times the rank-two zero-spectral projection; the conclusion asserted in this case is the trace identity (20).

###### Proof.

There are at least two zero Jordan blocks by Lemma 2.1. On the nonzero primary part, $r(\nu)=0$ by Cayley–Hamilton. On the zero primary part, $p_{\nu}(\nu)=\nu_{0}^{h-2}r(\nu_{0})$, where $r(\nu_{0})$ is invertible. This is nonzero precisely when a zero Jordan block has size at least $h-1$. With at least two blocks and total size $h$, this is exactly $[h-1,1]$. For $h=2$ the asserted projection formula follows directly.

Now assume the partition is $[h-1,1]$ with $h\geq 3$, and put $R=p_{\nu}(\nu)$. This matrix has rank one. Equation (20), for every paired direction by (12), puts $R$ in the trace annihilator of the paired derivative. The last assertion of Proposition 4.1 gives exactly the two exclusive alternatives in (24). ∎

For nilpotent $\nu$ and $m\geq 3$, the scalar identity $\operatorname{tr}(\nu^{m-2}H)=0$ is nonvacuous exactly at type $[m-1,1]$. At $m=2$, $\nu=0$ but $p_{\nu}(\nu)=I$, so it says $\operatorname{tr}H=0$. At type $[2,2]$ in dimension four, $\nu^{2}=0$ makes this scalar identity vacuous; the full coefficient is treated in Proposition 5.9.

###### Theorem 4.4 (The three-dimensional rank-one mechanism).

Let $N,C\in M_{3}(\mathbb{C})$ be nilpotent, $S=N+C$ invertible, $\beta=S^{-1}$, and $\nu=N\beta C\neq 0$ nilpotent. Then $\operatorname{rank}\nu=1$, $\nu^{2}=0$, and its Jordan type is $[2,1]$: zero has algebraic multiplicity three and geometric multiplicity two. Moreover:

- (1) Both inputs are regular nilpotents and $\ker\nu=\ker N\oplus\ker C=\langle u\rangle\oplus\langle v\rangle$.

- (2) Exactly one of $\ker N\subseteq\operatorname{im}C$ and $\ker C\subseteq\operatorname{im}N$ holds.

- (3) In the first case $N\nu=0=\nu C$ and $\operatorname{im}\nu=\ker N$; in the second case $C\nu=0=\nu N$ and $\operatorname{im}\nu=\ker C$. The opposite left product is nonzero in each case.

- (4) If $\nu=v_{0}w^{T}$, $P_{\ell}=N\beta$ and $P_{r}=\beta N$, then, for every $X,Y\in M_{3}(\mathbb{C})$,

  $$w^{T}\bigl(X(I-P_{r})-P_{\ell}X-NYN\bigr)v_{0}=0,\qquad\text{equivalently }\operatorname{tr}(\nu H(X,Y))=0.$$

###### Proof.

Lemma 2.1 gives rank one and two independent input kernel lines; thus each input is regular. A nonzero nilpotent matrix of rank one has the stated square and Jordan type. The field-independent incidence argument in Remark 3.2 gives (2) and the corresponding image-line identities. In the first case, $\operatorname{im}\nu=\langle u\rangle=\ker N$, so $N\nu=0$. Proposition 4.3, here with $p_{\nu}(\nu)=\nu$, then gives $\nu C=0$: its other alternative would also give $C\nu=0$, impossible since $S\nu\neq 0$. In particular $C\nu\neq 0$. Exchanging the inputs proves the second case. The last assertion is (21) and $\operatorname{tr}(v_{0}w^{T}H)=w^{T}Hv_{0}$. ∎

###### Lemma 4.5 (A simultaneous normal form).

For nilpotent $N,C\in M_{3}(\mathbb{C})$ with invertible sum and nonzero nilpotent residue, an exchange of the inputs if necessary, followed by simultaneous similarity, gives

$$N=E_{12}+E_{23},\qquad C=uE_{12}+vE_{31}+wE_{32},\qquad uv(1+u)\neq 0.$$

In these coordinates,

$$\beta=\begin{pmatrix}-w/[v(1+u)]&0&1/v\\ 1/(1+u)&0&0\\ 0&1&0\end{pmatrix},\qquad\nu=\frac{u}{1+u}E_{12}.$$

The fixed-coupling determinant coefficient and the canonical parameters used below are

$$\displaystyle\kappa(X) \displaystyle=-\frac{u}{1+u}X_{31}X_{23}, \displaystyle\alpha \displaystyle=\frac{u-1}{u+1}, \displaystyle q \displaystyle=-\frac{w}{v(1+u)}, \displaystyle d \displaystyle=\frac{1}{v(1+u)}.$$

Here $\alpha=3-2\operatorname{tr}(N\beta)$, $q=\operatorname{tr}\beta$, $d=\det\beta$.

###### Proof.

The field-independent normal-form reduction in Remark 3.2 gives (25) over $\mathbb{C}$, including $uv(1+u)\neq 0$. Direct multiplication gives $\beta$ and $\nu$, and $\operatorname{adj}N=E_{13}$, $\operatorname{adj}C=uvE_{32}$. Substitution in (29) below gives $\kappa$, while the traces and determinant give the remaining parameters. ∎

Exchanging $N$ and $C$ replaces $\alpha$ by $-\alpha$ and leaves $q$ and $d$ unchanged, since $\operatorname{tr}(C\beta)=3-\operatorname{tr}(N\beta)$. The polynomial $\kappa(X)$ is unchanged by (29). Exchanging an actual fixed-coupling path also replaces $X$ by $-X$, which leaves $\kappa$ unchanged because it is quadratic.

In these coordinates, Proposition 4.1 describes the full paired derivative image by the two independent conditions

$$H_{21}=H_{33}=0.$$

Indeed $K_{N}=\langle e_{1}\rangle$, $K_{C}=\langle e_{3}\rangle$, $L_{N}=\langle e_{3}^{T}\rangle$ and $L_{C}=\langle e_{2}^{T}\rangle$. For paired first derivatives $X,Z$, one also has

$$H_{31}=X_{31},\qquad H_{23}=Z_{23},\qquad\kappa_{\rm raw}=\frac{u}{1+u}H_{23}H_{31},$$

with $\kappa_{\rm raw}$ as in (27) below. Thus both universal linear constraints, and the first determinant coefficient, are visible in the same normal form.

In particular the two exceptional hyperplanes are distinct. For a complex linear space $L\subseteq M_{3}(\mathbb{C})$, $\kappa|_{L}\equiv 0$ if and only if $L\subseteq\{X_{31}=0\}$ or $L\subseteq\{X_{23}=0\}$, since the polynomial algebra on $L$ has no zero divisors. A reducible algebraic set may have components in both hyperplanes. Also $\alpha=0$ exactly when $u=1$, and $\alpha$ is never $1$ or $-1$. These facts identify the first exceptional locus without classifying its finer eigenvalue rates.

## 5. Matrix eigenvalue splitting

All paths in this section are analytic in a complex parameter.

For an analytic input path with nilpotent base inputs, invertible input sum and nilpotent base residue, all nonleading characteristic coefficients are $O(\varepsilon)$. Proposition 4.2 gives the stronger $O(\varepsilon^{2})$ estimate for the coefficients of $\lambda$ and $1$, from identities along the full path. This information is additional to the first-order derivative image in Proposition 4.1. The splitting arguments compare these coefficient orders after rescaling the spectral variable. Theorems 5.2 and 5.5 impose additional nonvanishing conditions for their generic exact laws.

By a *local ramified parameter* we mean $\varepsilon=\zeta^{k}$ for a positive integer $k$. Roots of a monic polynomial $P$ with coefficients holomorphic near $\varepsilon=0$ admit such parametrizations. Indeed, take its square-free part $Q$ over the field of meromorphic germs. Since $Q\mid P\mid Q^{\deg P}$, a sufficiently small punctured disk has no poles in these polynomial identities and no zeros of the discriminant of $Q$. Thus the roots of $Q$ are precisely the distinct roots of $P$ and form a finite unbranched cover. A power substitution kills their permutation monodromy, making each branch single-valued and holomorphic off zero. The original monic polynomial has bounded coefficients and hence uniformly bounded roots; removable singularities extend each branch holomorphically across zero. Retaining the constant multiplicities on the punctured disk gives a polynomial factorization that extends across zero. These convergent Puiseux parametrizations therefore include repeated limiting roots.

For matrices, write

$$\operatorname{gap}(T)=d(0,\sigma(T)\setminus\{0\}),\qquad d(0,\varnothing)=+\infty.$$

Thus the gap excludes permanent zero roots. The estimates below concern the indicated path; a generic exact law is stated only with its specified nonvanishing coefficients.

### 5.1. The three-dimensional nilpotent boundary

###### Theorem 5.1 (A two-thirds bound for every analytic raw path).

Let $N,C\in M_{3}(\mathbb{C})$ be nilpotent, $N+C$ invertible, and $\nu=N(N+C)^{-1}C\neq 0$ nilpotent. Put $\beta=(N+C)^{-1}$. For analytic raw paths $a_{\varepsilon},b_{\varepsilon}$ through $N,\beta$, every eigenvalue of $T_{\varepsilon}=a_{\varepsilon}-a_{\varepsilon}b_{\varepsilon}a_{\varepsilon}$ satisfies

$$\lambda_{j}(\varepsilon)=O(|\varepsilon|^{2/3}).$$

The constants are for the fixed base and path. In particular, no branch has a nonzero leading term of order $\varepsilon^{1/2}$.

###### Proof.

Write

$$\chi_{T_{\varepsilon}}(\lambda)=\lambda^{3}+A_{1}(\varepsilon)\lambda^{2}+A_{2}(\varepsilon)\lambda+A_{3}(\varepsilon).$$

The limiting trace is zero, so $A_{1}=O(\varepsilon)$. Proposition 4.2 gives $A_{2},A_{3}=O(\varepsilon^{2})$. For $\varepsilon\neq 0$, substitute $\lambda=|\varepsilon|^{2/3}z$ and divide by $|\varepsilon|^{2}$. The new coefficients have orders $O(|\varepsilon|^{1/3})$, $O(|\varepsilon|^{2/3})$ and $O(1)$. A monic polynomial whose coefficients have modulus at most $B$ has every root in $|z|\leq 1+B$, by comparison with its leading term outside that disk. The roots $z$ are therefore bounded, proving the estimate and excluding a nonzero square-root leading term. ∎

###### Theorem 5.2 (First-jet dichotomy and generic fixed-coupling exponent).

Let $N,C\in M_{3}(\mathbb{C})$ be nilpotent with invertible sum, put $\beta=(N+C)^{-1}$, and assume $\nu=N\beta C\neq 0$ is nilpotent. For analytic paired-input paths through $N,C$, set $X=A^{\prime}_{0}$, $Z=C^{\prime}_{0}$ and $T_{\varepsilon}=A_{\varepsilon}(A_{\varepsilon}+C_{\varepsilon})^{-1}C_{\varepsilon}$. Put

$$\kappa_{\rm raw}=\det(\beta)\operatorname{tr}(\operatorname{adj}(N)X)\operatorname{tr}(\operatorname{adj}(C)Z).$$

If $\kappa_{\rm raw}\neq 0$, both inputs are invertible for small nonzero parameter, and on a local Puiseux parameter the output roots are

$$\lambda_{j}(\varepsilon)=\omega_{j}\kappa_{\rm raw}^{1/3}\varepsilon^{2/3}+O(\varepsilon),\qquad\omega_{j}^{3}=1.$$

If $\kappa_{\rm raw}=0$, every output eigenvalue is $O(|\varepsilon|)$. Moreover, for $H=T^{\prime}_{0}$ and $\nu=v_{0}w^{T}$,

$$\kappa_{\rm raw}=w^{T}\operatorname{adj}(H)v_{0}.$$

For affine fixed coupling, $A_{\varepsilon}=N+\varepsilon X$, $C_{\varepsilon}=C-\varepsilon X$, the coefficient is

$$\kappa(X)=-\det(\beta)\operatorname{tr}(\operatorname{adj}(N)X)\operatorname{tr}(\operatorname{adj}(C)X).$$

Its nonzero set is nonempty and Zariski open in the full direction space $M_{3}(\mathbb{C})$: it is the complement of the two hyperplanes defined by the displayed trace factors.

###### Proof.

The exact factorization (23) gives

$$\det T_{\varepsilon}=\kappa_{\rm raw}\varepsilon^{2}+O(\varepsilon^{3}).$$

Together with Proposition 4.2, this yields

$$\chi_{T_{\varepsilon}}(\lambda)=\lambda^{3}+O(\varepsilon)\lambda^{2}+O(\varepsilon^{2})\lambda-\kappa_{\rm raw}\varepsilon^{2}+O(\varepsilon^{3}).$$

If $\kappa_{\rm raw}\neq 0$, put $\varepsilon=\zeta^{3}$ and $\lambda=\zeta^{2}w$. Division by $\zeta^{6}$ gives an analytic equation whose limiting polynomial is $w^{3}-\kappa_{\rm raw}$. Its three roots are simple and nonzero, so the analytic implicit-function theorem gives the stated expansions. The two input determinants have nonzero first derivatives, which also gives their punctured invertibility. If $\kappa_{\rm raw}=0$, put $\lambda=\varepsilon z$ and divide (30) by $\varepsilon^{3}$. The resulting monic cubic has bounded coefficients; the same root bound gives $\lambda_{j}=O(|\varepsilon|)$.

For (28), multilinearity gives

$$\det(\nu+\varepsilon H+O(\varepsilon^{2}))=\varepsilon^{2}w^{T}\operatorname{adj}(H)v_{0}+O(\varepsilon^{3}).$$

Terms containing two columns from the rank-one $\nu$ vanish. Consequently an output term of order two cannot contribute to the quadratic determinant coefficient. Comparing coefficients proves the identity. Finally fixed coupling gives $Z=-X$. Both limiting inputs have rank two by Theorem 4.4, so both adjugates are nonzero and the two trace factors are nonzero linear functionals. Their product is a nonzero polynomial, proving genericity. ∎

The formula also applies to nonaffine fixed-coupling paths, with $Z=-X$, and to arbitrary raw paths via (12). On $\kappa_{\rm raw}=0$, the conclusion is an upper bound; nonzero linear leading terms are not asserted.

###### Remark 5.3 (The relevant perturbation coefficient).

The cancelled scalar $\operatorname{tr}(\nu H)$ belongs to the length-two Jordan chain in type $[2,1]$. Its vanishing does not isolate two analytic eigenvalues or imply semisimplicity, linear splitting, or a square-root series: all three branches can interact. The two-thirds phenomenon is classical [11, pp. 805 and 811]; the statements above identify the cancellation and determinant factorization forced by the Hua input map. The generic leading data depend on $H$ by (28). On the exceptional locus, higher output terms can be essential, as Remark 5.8 shows. Our implicit-function arguments use the explicitly identified simple nonzero rescaled roots.

### 5.2. Other zero-primary types and higher dimensions

###### Corollary 5.4 (Other base types and a higher-dimensional bound).

Let $A_{\varepsilon},C_{\varepsilon}\in M_{m}(\mathbb{C})$, $m\geq 2$, be analytic through nilpotent $N,C$, with $N+C$ invertible. Put $\beta=(N+C)^{-1}$, $X=A^{\prime}_{0}$, $Z=C^{\prime}_{0}$, and let $T_{\varepsilon}=\mathcal{P}(A_{\varepsilon},C_{\varepsilon})$, $\nu=T_{0}$. Define $\kappa_{\rm raw}$ by the formula (27) in this dimension.

- (1) Suppose zero has algebraic multiplicity exactly two in $\nu$. Then $\nu\sim 0_{2}\oplus M$ with $M$ invertible. Put $d_{0}=\det M$, with $d_{0}=1$ if $m=2$. The two roots tending to zero are $O(|\varepsilon|)$. If $\kappa_{\rm raw}\neq 0$, they are analytic and satisfy

  $$\lambda_{\pm}(\varepsilon)=\pm\sqrt{-\kappa_{\rm raw}/d_{0}}\,\varepsilon+O(\varepsilon^{2}).$$

  If $\kappa_{\rm raw}=0$, the sharper bound is

  $$\lambda_{\pm}(\varepsilon)=O(|\varepsilon|^{3/2}).$$

  The remaining roots stay separated from zero. In particular, for $m=3$ and nonnilpotent $\nu$, one has $d_{0}=\tau=\operatorname{tr}\nu\neq 0$, and the remaining root is $\tau+O(\varepsilon)$. If $\nu=0$, in any dimension all output roots are $O(|\varepsilon|)$.

- (2) If $m\geq 4$ and $\nu$ is nilpotent, every output root satisfies

  $$\lambda_{j}(\varepsilon)=O\bigl(|\varepsilon|^{1/(m-2)}\bigr).$$

All estimates concern the specified fixed path. Neither (32) nor (33) asserts an exact exponent for every such path.

###### Proof.

For (1), Lemma 2.1 gives $\dim\ker\nu\geq 2$, so the zero primary part is semisimple. Its characteristic factor $\lambda^{2}$ is coprime to the nonzero-primary factor. The linearization of multiplication on the two monic factors is bijective by coprimality, so the analytic implicit-function theorem gives

$$\chi_{T_{\varepsilon}}(\lambda)=g_{\varepsilon}(\lambda)\bigl(\lambda^{2}+b_{1}(\varepsilon)\lambda+b_{2}(\varepsilon)\bigr),\qquad g_{0}(0)=(-1)^{m-2}d_{0}\neq 0.$$

Here $g_{\varepsilon}$ is monic of degree $m-2$ and equals $1$ when $m=2$. The exact determinant factorization (23) gives

$$\det T_{\varepsilon}=\kappa_{\rm raw}\varepsilon^{2}+O(\varepsilon^{3}),\qquad b_{2}(\varepsilon)=\frac{\kappa_{\rm raw}}{d_{0}}\varepsilon^{2}+O(\varepsilon^{3}).$$

The full coefficient of $\lambda$ is $O(\varepsilon^{2})$ by Proposition 4.2, and equals $g_{\varepsilon}(0)b_{1}+g^{\prime}_{\varepsilon}(0)b_{2}$. Thus $b_{1}=O(\varepsilon^{2})$. When $\kappa_{\rm raw}\neq 0$, substitute $\lambda=\varepsilon w$ in the quadratic and divide by $\varepsilon^{2}$. The resulting analytic equation has the two simple limiting roots $\pm\sqrt{-\kappa_{\rm raw}/d_{0}}$, proving (31). When $\kappa_{\rm raw}=0$, $b_{2}=O(\varepsilon^{3})$, and the quadratic formula gives (32). The nonzero cluster stays separated by continuity. In dimension three its single root is simple, giving the stated analytic expansion. If $\nu=0$, the estimate $T_{\varepsilon}=O(\varepsilon)$ bounds every eigenvalue directly.

For (2), write

$$\chi_{T_{\varepsilon}}(\lambda)=\lambda^{m}+\sum_{k=1}^{m}a_{k}(\varepsilon)\lambda^{m-k}.$$

All $a_{k}=O(\varepsilon)$, and the last two are $O(\varepsilon^{2})$ by Proposition 4.2. Set $\lambda=|\varepsilon|^{1/(m-2)}z$ and divide by $|\varepsilon|^{m/(m-2)}$. For $k\leq m-2$ the new coefficient has order $|\varepsilon|^{1-k/(m-2)}$; the last two have orders $|\varepsilon|^{(m-3)/(m-2)}$ and $|\varepsilon|^{(m-4)/(m-2)}$. These exponents are nonnegative, so the resulting monic polynomial has bounded coefficients and bounded roots. ∎

The exceptional estimate (32) is sharp already for affine fixed coupling in dimension three. Take

$$N=E_{12}+E_{23},\qquad C=\begin{pmatrix}-2&1&0\\ -4&2&0\\ 1&0&0\end{pmatrix},\qquad X=E_{21}+E_{23}+E_{33}.$$

Both base inputs are regular nilpotent, $\det(N+C)=2$, and $\nu=\tfrac{1}{2}E_{12}+E_{22}$. For $A_{\varepsilon}=N+\varepsilon X$, $C_{\varepsilon}=C-\varepsilon X$, direct multiplication gives

$$\det A_{\varepsilon}=-\varepsilon^{2},\qquad\det C_{\varepsilon}=-\varepsilon(1+\varepsilon),$$

and

$$\chi_{T_{\varepsilon}}(\lambda)=\lambda^{3}+(3\varepsilon^{2}-\varepsilon-1)\lambda^{2}+\tfrac{1}{2}\varepsilon^{2}\lambda-\tfrac{1}{2}\varepsilon^{3}(1+\varepsilon).$$

Thus $\kappa_{\rm raw}=0$. Substituting $\varepsilon=\zeta^{2}$, $\lambda=\zeta^{3}w$ and dividing by $\zeta^{6}$ gives

$$\zeta^{3}w^{3}+(3\zeta^{4}-\zeta^{2}-1)w^{2}+\tfrac{1}{2}\zeta w-\tfrac{1}{2}(1+\zeta^{2})=0.$$

Its simple limiting roots are $w_{0}=\pm i/\sqrt{2}$; implicit differentiation gives $w^{\prime}(0)=1/4$. Consequently the small roots are

$$\lambda_{\pm}=\pm\frac{i}{\sqrt{2}}\varepsilon^{3/2}+\frac{1}{4}\varepsilon^{2}+O(\varepsilon^{5/2})$$

on the local ramified parameter. This example concerns a nonnilpotent base residue and is distinct from Theorem 5.2.

If the nilpotency index of $\nu$ is $k$, then $T_{\varepsilon}^{k}=O(\varepsilon)$ gives the elementary bound $O(|\varepsilon|^{1/k})$. Thus (33) improves that estimate precisely at type $[m-1,1]$; for $k\leq m-2$ the index estimate is at least as strong.

###### Theorem 5.5 (Generic splitting at an extremal nilpotent residue).

Let $m\geq 4$, let $N,C\in M_{m}(\mathbb{C})$ be nilpotent with invertible sum, and assume $\nu=N(N+C)^{-1}C$ has Jordan type $[m-1,1]$. For analytic paired-input paths $A_{\varepsilon},C_{\varepsilon}$ through $N,C$, put $\beta=(N+C)^{-1}$, $X=A^{\prime}_{0}$, $Z=C^{\prime}_{0}$, $T_{\varepsilon}=\mathcal{P}(A_{\varepsilon},C_{\varepsilon})$ and

$$H=T^{\prime}_{0},\qquad c_{1}=\operatorname{tr}(\nu^{m-3}H),\qquad\kappa_{\rm raw}=\det(\beta)\operatorname{tr}(\operatorname{adj}(N)X)\operatorname{tr}(\operatorname{adj}(C)Z).$$

Suppose $c_{1}\kappa_{\rm raw}\neq 0$. Both perturbed inputs and $T_{\varepsilon}$ are then invertible for small nonzero parameter. If $m\geq 5$, on a local ramified parameter the roots form two groups:

$$\displaystyle\lambda_{j}(\varepsilon) \displaystyle=\alpha_{j}\varepsilon^{1/(m-2)}(1+o(1)), \displaystyle\alpha_{j}^{m-2} \displaystyle=c_{1},\quad 1\leq j\leq m-2,$$

$$\displaystyle\lambda_{\pm}(\varepsilon) \displaystyle=\pm\sqrt{(-1)^{m}\kappa_{\rm raw}/c_{1}}\,\varepsilon^{1/2}(1+o(1)).$$

Here the $\alpha_{j}$ are the distinct roots of $z^{m-2}-c_{1}$. If $m=4$, the leading multiset is

$$\{z_{j}\varepsilon^{1/2}(1+o(1)):1\leq j\leq 4\},\qquad z_{j}^{4}-c_{1}z_{j}^{2}+\kappa_{\rm raw}=0,$$

with roots counted with multiplicity.

At every such base, $c_{1}\kappa_{\rm raw}\neq 0$ defines a nonempty Zariski-open set in the unrestricted paired direction space $M_{m}(\mathbb{C})^{2}$ and also in the fixed-coupling direction space $Z=-X$. These genericity assertions concern first derivatives; the leading laws hold for every analytic path with those derivatives.

The two groups reflect the leading balances in

$$\lambda^{m}-c_{1}\varepsilon\lambda^{2}+(-1)^{m}\kappa_{\rm raw}\varepsilon^{2}.$$

For $m\geq 5$, balancing the first two terms predicts $\lambda^{m-2}\sim c_{1}\varepsilon$, while balancing the last two predicts $\lambda^{2}\sim(-1)^{m}\kappa_{\rm raw}\varepsilon/c_{1}$. At $m=4$ the two scales coincide, and all three terms enter the quartic balance. The proof below controls the remaining coefficients and accounts for every root.

###### Proof.

Write $\chi_{T_{\varepsilon}}(\lambda)=\lambda^{m}+\sum_{k=1}^{m}a_{k}(\varepsilon)\lambda^{m-k}$. Since $\nu$ is nilpotent,

$$\operatorname{adj}(\lambda I-\nu)=\sum_{j=0}^{m-1}\lambda^{m-1-j}\nu^{j}.$$

Differentiating the determinant gives $a^{\prime}_{k}(0)=-\operatorname{tr}(\nu^{k-1}H)$. Thus, with $q=m-2$,

$$a_{q}=-c_{1}\varepsilon+O(\varepsilon^{2}),\qquad a_{m-1}=O(\varepsilon^{2}),\qquad a_{m}=(-1)^{m}\kappa_{\rm raw}\varepsilon^{2}+O(\varepsilon^{3}),$$

where the last two assertions follow from Proposition 4.2 and (23). All other coefficients are $O(\varepsilon)$.

For $m\geq 5$, set $\varepsilon=\zeta^{2q}$. Substitution of $\lambda=\zeta^{2}w$ and division by $\zeta^{2m}$ give an equation holomorphic at $\zeta=0$ whose limiting polynomial is

$$w^{m}-c_{1}w^{2}=w^{2}(w^{q}-c_{1}).$$

The $q$ nonzero roots are simple, so the analytic implicit-function theorem gives $q$ roots with the first asymptotics in (35). Next substitute $\lambda=\zeta^{q}v$ in the original polynomial and divide by $\zeta^{4q}$. Every term again has a nonnegative power of $\zeta$: the monic term has exponent $q(q-2)>0$, and a term with $k<q$ has exponent at least $q(q-k)>0$. The limiting equation is

$$-c_{1}v^{2}+(-1)^{m}\kappa_{\rm raw}=0.$$

Its two roots are simple and nonzero, giving the remaining pair. The two scales are distinct because $q>2$, and these roots account for the degree $m$. For $m=4$, use $\varepsilon=\zeta^{2}$, $\lambda=\zeta w$ and divide by $\zeta^{4}$. The resulting monic polynomial is holomorphic at zero and tends to $w^{4}-c_{1}w^{2}+\kappa_{\rm raw}$. Root continuity gives (36). The opening ramification argument supplies local Puiseux parametrizations even when the limiting roots repeat; only the displayed leading multiset and relative $o(1)$ remainder are asserted.

It remains to prove genericity at every base. Lemma 2.1 forces both input ranks to be $m-1$, so their adjugates are nonzero. Put $G=\nu^{m-3}$ and $R=\nu^{m-2}$. By Proposition 4.3, after exchanging the inputs if necessary, $NR=0=RC$. Consequently

$$RN=RS\neq 0,\qquad RN=\nu GN=C\beta NGN,$$

so $NGN\neq 0$. The trace formula in Proposition 4.1 therefore shows that $c_{1}=\operatorname{tr}(GL(X,Z))$ is a nonzero paired-direction functional.

For fixed coupling, that functional vanishes identically exactly when $CGC=NGN$. We show that this equality is impossible. The rank-one space $\operatorname{im}R$ equals $\ker N$; choose a nonzero $x_{1}$ in it and $x_{2}\in\operatorname{im}G$ with $\nu x_{2}=x_{1}$. Then $\operatorname{im}G=\langle x_{1},x_{2}\rangle$, $Nx_{1}=0$, and $\operatorname{im}NGN=\langle Nx_{2}\rangle\neq 0$. Since $\nu GC=RC=0$,

$$\operatorname{im}GC\subseteq\operatorname{im}G\cap\ker\nu=\langle x_{1}\rangle,\qquad\operatorname{im}CGC\subseteq\langle Cx_{1}\rangle.$$

The alleged equality would give $Nx_{2}=aCx_{1}$ for some $a\neq 0$. Applying $C\beta$ and using $C\beta N=\nu$, $C\beta C=C-\nu$ and $\nu x_{1}=0$ gives $x_{1}=aCx_{1}$. This contradicts nilpotence of $C$. Thus $c_{1}$ is nonzero also on the fixed-coupling direction space.

In each of the two direction spaces, the two determinant-derivative factors in $\kappa_{\rm raw}$ are nonzero linear functionals. Their product with $c_{1}$ is a nonzero polynomial over $\mathbb{C}$, so its nonzero set is nonempty and Zariski open. Finally $\kappa_{\rm raw}\neq 0$ makes the first derivatives of both input determinants nonzero. This proves punctured invertibility of the inputs and, by the determinant factorization, of the output. ∎

For $m\geq 5$, the maximal root modulus in (35) has two-sided order $|\varepsilon|^{1/(m-2)}$, whereas the spectral gap has order $|\varepsilon|^{1/2}$. At $m=4$ both have order $|\varepsilon|^{1/2}$; the partition here is $[3,1]$, distinct from the square-zero type $[2,2]$ in Proposition 5.9. The dimension-three endpoint is Theorem 5.2, with its $2/3$ law. A path keeping both inputs nilpotent has $\kappa_{\rm raw}=0$ and retains at least two zero roots; the genericity assertion above is in the unrestricted raw direction spaces.

If both inputs remain nilpotent along a path, Lemma 2.1 gives at least two permanent zero eigenvalues. In dimension three the characteristic polynomial is exactly $\lambda^{2}(\lambda-\operatorname{tr}T_{\varepsilon})$, so the only possibly moving branch is analytic. In every dimension $m\geq 4$, the bound (33) is nevertheless sharp even while both inputs remain regular nilpotent.

Indeed, put

$$J=\sum_{i=1}^{m-2}E_{i,i+1},\qquad N=2J+E_{m1},\qquad C=2J+E_{m-1,m},$$

and set $R=E_{m-1,1}$, $U_{\varepsilon}=I+\varepsilon R$, $C_{\varepsilon}=U_{\varepsilon}CU_{\varepsilon}^{-1}$. The matrices $N,C$ are regular nilpotent: their nonzero edges each form one chain through all $m$ basis vectors. Since $R^{2}=0$, $U_{\varepsilon}^{-1}=I-\varepsilon R$, so $C_{\varepsilon}$ remains regular nilpotent for every parameter. Writing $S_{0}=N+C=4J+E_{m-1,m}+E_{m1}$, direct ordered multiplication gives

$$C_{\varepsilon}-C=2\varepsilon(E_{m-1,2}-E_{m-2,1}),\qquad B_{\varepsilon}:=S_{0}^{-1}(C_{\varepsilon}-C)=2\varepsilon E_{m2}-\tfrac{1}{2}\varepsilon E_{m-1,1}.$$

Here $B_{\varepsilon}^{2}=0$, and hence

$$(N+C_{\varepsilon})^{-1}=(I-B_{\varepsilon})S_{0}^{-1},\qquad\det(N+C_{\varepsilon})=(-1)^{m-1}4^{m-2}.$$

Also $S_{0}^{-1}N=\operatorname{diag}(1,1/2,\ldots,1/2,0)$ and $NB_{\varepsilon}=-\varepsilon E_{m-2,1}$. Substitution in $\mathcal{P}(N,C_{\varepsilon})=N-N(N+C_{\varepsilon})^{-1}N$ therefore gives

$$\mathcal{P}(N,C_{\varepsilon})=J-\varepsilon E_{m-2,1},\qquad\chi_{\mathcal{P}(N,C_{\varepsilon})}(\lambda)=\lambda^{2}(\lambda^{m-2}+\varepsilon).$$

For the characteristic polynomial, the first $m-2$ coordinates form an invariant companion block; the quotient has zero diagonal blocks of total dimension two. Thus two roots stay zero and the other $m-2$ have exact modulus $|\varepsilon|^{1/(m-2)}$. At zero parameter the residue has type $[m-1,1]$. This sharpness family has $\kappa_{\rm raw}=0$, consistently with the permanent zero roots; the generic laws in which every root moves leave the nilpotent-input class.

*A constant reflexive inverse.* A reflexive inverse of $T$ is a matrix $G$ satisfying $TGT=T$ and $GTG=G$; commutation is not required. For $T_{\varepsilon}=\mathcal{P}(N,C_{\varepsilon})$ in (37), put $q=m-2$ and $G_{J}=J^{T}=\sum_{i=1}^{q}E_{i+1,i}$. Direct multiplication gives

$$T_{\varepsilon}G_{J}=P:=\operatorname{diag}(I_{q},0,0),\qquad PT_{\varepsilon}=T_{\varepsilon},\qquad G_{J}P=G_{J}.$$

Thus $G_{J}$ is a reflexive inverse of every $T_{\varepsilon}$. Moreover $G_{J}^{q}=E_{q+1,1}\neq 0$, $G_{J}^{q+1}=0$ and $\|G_{J}\|=1$. The sharp fractional eigenvalue scale $|\varepsilon|^{1/(m-2)}$ therefore coexists with a constant nilpotent reflexive inverse of norm one.

*A fixed-sum path with every root moving.* Keep the base $N,C,J$ used in (37), and put $q=m-2\geq 2$. Set

$$X=E_{q+1,m}+E_{m1}+E_{q1},\qquad\widetilde{A}_{\varepsilon}=N+\varepsilon X,\qquad\widetilde{C}_{\varepsilon}=C-\varepsilon X.$$

Their sum is fixed and invertible, with

$$\beta=(N+C)^{-1}=\tfrac{1}{4}J^{T}+E_{m,q+1}+E_{1m},\qquad\det(N+C)=(-1)^{m-1}4^{q}.$$

The ordered products $X\beta X=X$, $X\beta C=E_{q+1,m}$ and $N\beta X=E_{m1}+\tfrac{1}{2}E_{q1}$ give

$$\displaystyle\widetilde{T}_{\varepsilon} \displaystyle=\mathcal{P}(\widetilde{A}_{\varepsilon},\widetilde{C}_{\varepsilon})$$

$$\displaystyle=J-\varepsilon(\varepsilon+\tfrac{1}{2})E_{q1}+\varepsilon(1-\varepsilon)E_{q+1,m}-\varepsilon(1+\varepsilon)E_{m1},$$

$$\displaystyle\chi_{\widetilde{T}_{\varepsilon}}(\lambda) \displaystyle=\lambda^{m}+(\varepsilon/2+\varepsilon^{2})\lambda^{2}+\varepsilon^{2}-\varepsilon^{4}.$$

For the characteristic polynomial, put $u=\varepsilon(\varepsilon+1/2)$ and $B=\lambda I_{q}-J_{q}+uE_{q1}$, where $J_{q}=\sum_{i=1}^{q-1}E_{i,i+1}$. Then $\det B=\lambda^{q}+u$ and $e_{1}^{T}B^{-1}e_{q}=(\lambda^{q}+u)^{-1}$ over the rational-function field. The Schur complement of this upper-left block in $\lambda I-\widetilde{T}_{\varepsilon}$ gives $\lambda^{2}(\lambda^{q}+u)+\varepsilon^{2}(1-\varepsilon^{2})$. Polynomial identity extends the formula to every $\lambda$. Expanding the input determinants gives

$$\det\widetilde{A}_{\varepsilon}=(-1)^{m-1}2^{q}\varepsilon(1+\varepsilon),\qquad\det\widetilde{C}_{\varepsilon}=(-1)^{m}2^{q}\varepsilon(1-\varepsilon).$$

Thus $c_{1}=\operatorname{tr}(J^{m-3}\widetilde{T}^{\prime}_{0})=-1/2$ and $\kappa_{\rm raw}=(-1)^{m}$ in Theorem 5.5. Both inputs and the output are invertible for $0<|\varepsilon|<1$; the inputs are nilpotent only at the base in this neighborhood.

For $m\geq 5$, on a local ramified parameter the theorem gives

$$\begin{gathered}\lambda_{j}=\alpha_{j}\varepsilon^{1/q}(1+o(1)),\quad\alpha_{j}^{q}=-\tfrac{1}{2}\quad(1\leq j\leq q),\\ \lambda_{\pm}=\pm i\sqrt{2}\,\varepsilon^{1/2}(1+o(1)).\end{gathered}$$

Consequently

$$\max_{\lambda\in\sigma(\widetilde{T}_{\varepsilon})}|\lambda|\sim 2^{-1/q}|\varepsilon|^{1/q},\qquad\operatorname{gap}(\widetilde{T}_{\varepsilon})\sim\sqrt{2}\,|\varepsilon|^{1/2}.$$

At $m=4$, the limiting polynomial is $z^{4}+z^{2}/2+1$; all four roots move on the square-root scale. Thus (37) retains nilpotent inputs and two zero roots, while this fixed-sum path illustrates the generic law with every root moving.

### 5.3. Exact paths and full cancellation

###### Example 5.6 (An exact two-thirds path).

Let

$$N=E_{12}+E_{23},\quad C=E_{12}+E_{31},\quad\beta=\begin{pmatrix}0&0&1\\ 1/2&0&0\\ 0&1&0\end{pmatrix},\quad X=E_{23}+E_{31}.$$

For $A_{\varepsilon}=N+\varepsilon X$ and $C_{\varepsilon}=C-\varepsilon X$, one has $\nu=E_{12}/2$ and

$$T_{\varepsilon}=\begin{pmatrix}0&1/2&0\\ 0&0&-\varepsilon-\varepsilon^{2}\\ \varepsilon-\varepsilon^{2}&0&0\end{pmatrix},\qquad\det(\lambda I-T_{\varepsilon})=\lambda^{3}+\frac{\varepsilon^{2}-\varepsilon^{4}}{2}.$$

Also $\det A_{\varepsilon}=\varepsilon(1+\varepsilon)$ and $\det C_{\varepsilon}=\varepsilon(\varepsilon-1)$. All three eigenvalues therefore have leading exponent $2/3$. Adjoining a scalar core as in Section 6 gives $a_{\varepsilon}=1\oplus(N+\varepsilon X)$ and $b=\tfrac{1}{2}\oplus\beta$. The limiting configuration has a nonzero proper core and nonzero nilpotent residue. With the canonical Drazin inverse coordinates, the punctured configurations are classical, with core $I$, since both inputs are invertible. These inverse coordinates do not extend continuously through zero: a continuous extension of the ordinary inverses would invert the singular limiting inputs. Thus the raw path has no continuous lift through those limiting data in the finite-Drazin Hua class. It does have an analytic lift satisfying the commuting outer-inverse and intertwining equations: take $a^{\prime}_{\varepsilon}=c^{\prime}_{\varepsilon}=e=1\oplus 0$. Then $a_{\varepsilon}e=ea_{\varepsilon}=c_{\varepsilon}e=ec_{\varepsilon}=e$ and $eb=be$. For nonzero parameter the complementary input blocks are invertible, so the remainders of this constant selection are not nilpotent.

###### Theorem 5.7 (Canonical cubic and exact rate alternatives).

Let $N,C\in M_{3}(\mathbb{C})$ be nilpotent with invertible sum, $\beta=(N+C)^{-1}$, and nilpotent $\nu=N\beta C$, possibly zero. Put

$$\alpha=3-2\operatorname{tr}(N\beta),\qquad q=\operatorname{tr}\beta,\qquad d=\det\beta.$$

For $T_{\varepsilon}=(N+\varepsilon I)\beta(C-\varepsilon I)$,

$$\det(\lambda I-T_{\varepsilon})=\lambda^{3}-(\alpha\varepsilon-q\varepsilon^{2})\lambda^{2}+d\varepsilon^{6}.$$

If $\alpha=0$, its eigenvalues are exactly $\varepsilon^{2}$ times the nonzero roots of $w^{3}+qw^{2}+d$, counted with multiplicity. If $\alpha\neq 0$, their leading exponent list is $[1,5/2,5/2]$.

###### Proof.

For $\varepsilon\neq 0$, the input inverses terminate because $N^{3}=C^{3}=0$, and the parallel-sum formula gives

$$T_{\varepsilon}^{-1}=-\varepsilon^{-2}(N+C)+\varepsilon^{-3}(N^{2}-C^{2}).$$

Its trace is zero. The coefficient of $\lambda$ in the characteristic polynomial is $\det(T_{\varepsilon})\operatorname{tr}(T_{\varepsilon}^{-1})=0$. Direct expansion gives

$$T_{\varepsilon}=\nu+\varepsilon(C\beta-\beta N)-\varepsilon^{2}\beta.$$

Taking its trace gives $\operatorname{tr}T_{\varepsilon}=\alpha\varepsilon-q\varepsilon^{2}$, since $\operatorname{tr}\nu=0$ and $C\beta=I-N\beta$. The product of input determinants gives $\det T_{\varepsilon}=-d\varepsilon^{6}$. These formulas prove the cubic, including at zero by polynomial identity.

For $\alpha=0$, substitution $\lambda=\varepsilon^{2}w$ gives the fixed cubic. Its constant term is nonzero. For $\alpha\neq 0$, substitute $\lambda=\varepsilon w$ and divide by $\varepsilon^{3}$. The limiting polynomial is $w^{2}(w-\alpha)$, with a simple root at $\alpha$, giving one eigenvalue $\alpha\varepsilon+O(\varepsilon^{2})$. For the other two set $\varepsilon=\zeta^{2}$ and $\lambda=\zeta^{5}w$. Dividing the equation by $\zeta^{12}$ gives

$$\zeta^{3}w^{3}-(\alpha-q\zeta^{2})w^{2}+d=0.$$

The two roots $w=\pm\sqrt{d/\alpha}$ are simple at zero. For $G(\zeta,w)=\zeta^{3}w^{3}-(\alpha-q\zeta^{2})w^{2}+d$, one has $G_{\zeta}(0,w_{0})=0$ and $G_{w}(0,w_{0})\neq 0$. Hence the implicit branch has $w^{\prime}(0)=0$ and $w(\zeta)=w_{0}+O(\zeta^{2})$. The implicit-function theorem therefore gives $\lambda=\pm\sqrt{d/\alpha}\,\varepsilon^{5/2}(1+O(\varepsilon))$. ∎

###### Remark 5.8 (Path dependence does not exclude a generic rate).

At the limiting pair in Example 5.6, the canonical direction $X=I$ gives the cubic $\lambda^{3}+\varepsilon^{6}/2$, hence rates $[2,2,2]$. The direction in that example gives $[2/3,2/3,2/3]$ at the same limit, and both paths have nonzero first derivatives as input paths. Thus actual rates depend on direction, while Theorem 5.2 determines the generic rate in its specified direction space.

The canonical exponent is not always two. For $N=E_{12}+E_{23}$ and $C=2E_{12}+E_{31}$, the residue is $2E_{12}/3$, but

$$\det(\lambda I-T_{\varepsilon})=\lambda^{3}-\frac{\varepsilon}{3}\lambda^{2}+\frac{\varepsilon^{6}}{3}.$$

Its canonical rates are $[1,5/2,5/2]$.

Higher output terms can be essential on the exceptional locus. At the first limiting pair, the canonical derivative is $H=\operatorname{diag}(1/2,-1/2,0)$. The affine approximation has

$$\det(\lambda I-(\nu+\varepsilon H))=\lambda^{3}-\frac{\varepsilon^{2}}{4}\lambda,$$

and eigenvalues $0,\varepsilon/2,-\varepsilon/2$. The actual output includes $-\varepsilon^{2}\beta$ and has the cubic $\lambda^{3}+\varepsilon^{6}/2$. Here the quadratic output term changes the rates. By contrast, when $\kappa_{\rm raw}\neq 0$, equation (28) already determines the leading two-thirds coefficient from $H$.

###### Proposition 5.9 (Full cancellation and the rank-two boundary).

Let $N,C\in M_{m}(\mathbb{C})$, with $S=N+C$ invertible and $\beta=S^{-1}$, and suppose $\nu=N\beta C\neq 0$ has rank $r$. Choose $\nu=VW$, where $V$ has full column rank $r$ and $W$ has full row rank $r$. Set

$$H(X,Y)=X-X\beta N-N\beta X-NYN,\qquad\Gamma(X,Y)=WH(X,Y)V.$$

The identity $\Gamma(X,Y)=0$ for every raw direction $X,Y$ is equivalent to exactly one of the ordered alternatives

$$N\nu=0=\nu C,\qquad\text{or}\qquad C\nu=0=\nu N.$$

These conditions force $\nu^{2}=0$ and $m\geq 3r$. The dimension bound is attained by nilpotent input pairs for every $r\geq 1$; the inequality alone is not sufficient for a given pair. If $\nu^{2}=0$ is assumed, the fixed-coupling condition $\Gamma(X,0)=0$ for every $X$ is equivalent to the same alternatives. No nilpotence of $N,C$ is required for these assertions.

Now assume $\nu^{2}=0$, $m=4$ and $r=2$. Universal full cancellation is impossible. For any analytic raw output path through this base, put $\Gamma=WT^{\prime}_{0}V$. Then

$$\det T_{\varepsilon}=(\det\Gamma)\varepsilon^{2}+O(\varepsilon^{3}).$$

If $\det\Gamma\neq 0$ and $\gamma_{1},\gamma_{2}$ are the eigenvalues of $\Gamma$ with algebraic multiplicities, the leading multiset is

$$\lambda_{j,\pm}(\varepsilon)=\pm\sqrt{\gamma_{j}}\,\varepsilon^{1/2}(1+o(1)),\qquad j=1,2,$$

on a local ramified parameter. In particular all four eigenvalue moduli have two-sided order $|\varepsilon|^{1/2}$.

If the dimension-four inputs $N,C$ are nilpotent, the affine fixed-coupling directions satisfying

$$\kappa_{4}(X):=-\det(\beta)\operatorname{tr}(\operatorname{adj}(N)X)\operatorname{tr}(\operatorname{adj}(C)X)\neq 0$$

form a nonempty Zariski-open set. For every fixed-coupling direction, $\det\Gamma(X,0)=\kappa_{4}(X)$. On its nonzero set the law (40) holds, and both perturbed inputs are invertible for small nonzero parameter.

###### Proof.

By (12), unrestricted raw directions are equivalent to unrestricted paired directions. Proposition 4.1 gives

$$WL(X,Z)V=WC\beta X\beta CV+WN\beta Z\beta NV.$$

For compatible matrices $A,B$, the identity $AXB=0$ for every matrix $X$ holds exactly when $A=0$ or $B=0$: if both are nonzero, choose a column $u$ and a row $v$ with $Au\neq 0$, $vB\neq 0$ and use $X=uv$. Consequently universal cancellation is equivalent to

$$(WC=0\text{ or }CV=0),\qquad(WN=0\text{ or }NV=0).$$

The possibilities $WC=WN=0$ and $CV=NV=0$ would give $WS=0$ and $SV=0$, respectively, and are excluded by invertibility and full rank. The remaining two possibilities are exactly (38). They are exclusive, since both would imply $S\nu=0$. Each forces $\nu^{2}=0$ by the ordered identities (2). Full rank of $V,W$ then gives $WV=0$. The cancellation is independent of the factorization, since $WHV=0$ is equivalent to $\nu H\nu=0$.

For the fixed-coupling converse, suppose $\nu^{2}=0$ and $\Gamma(X,0)=0$ for every $X$. Full rank gives $WV=0$ and $\nu V=0$. We use the elementary matrix-coefficient argument: if $U,D\neq 0$ and $UXA=BXD$ for every compatible full matrix $X$, then $A=\alpha D$ and $B=\alpha U$ for a scalar $\alpha$. Indeed, comparison of the coefficient of $X_{ij}$ in entry $(p,q)$ gives $U_{pi}A_{jq}=B_{pi}D_{jq}$. Fix a nonzero entry of $U$, then one of $D$, to obtain the assertion.

The fixed-coupling cancellation equation is

$$WX(\beta CV)=(WN\beta)XV\qquad\text{for every }X.$$

It follows that $WN\beta=\alpha W$ and $\beta CV=\alpha V$. For $U=\beta C$, the identity $U-U^{2}=\beta\nu$ and $\nu V=0$ imply $\alpha(1-\alpha)V=0$, so $\alpha=0$ or $1$. At $\alpha=0$, $WN=0$ and $CV=0$; at $\alpha=1$, $WC=0$ and $NV=0$. These give (38), whose converse follows from the unrestricted result already proved.

If $N\nu=0=\nu C$, then $\operatorname{rank}N,\operatorname{rank}C\leq m-r$. Lemma 2.1 gives $r=\operatorname{rank}N+\operatorname{rank}C-m\leq m-2r$, hence $m\geq 3r$; the other orientation is symmetric. For sharpness, take $r$ direct sums of $N_{*}=E_{12}+E_{23}$, $C_{*}=E_{12}+E_{31}$. Each residue is $E_{12}/2$ with $N_{*}\nu_{*}=0=\nu_{*}C_{*}$. The sum pair has $m=3r$, residue of type $[2^{r},1^{r}]$, and universal cancellation even for directions with off-block entries, by the criterion just proved. The numerical bound alone is not sufficient for arbitrary inputs: in $M_{3}(\mathbb{C})$, take $N=E_{12}+E_{33}$ and $C=I-N$. Then $S=I$ and $\nu=E_{12}$, but $C\nu=\nu C=\nu\neq 0$, so neither alternative holds.

Now suppose $\nu^{2}=0$, $m=4$, $r=2$. Choose a two-column matrix $Z_{0}$ with $WZ_{0}=I_{2}$. Since $\ker W=\operatorname{im}V$, the matrix $P=(V,Z_{0})$ is invertible, and

$$P^{-1}\nu P=\begin{pmatrix}0&I_{2}\\ 0&0\end{pmatrix},\qquad P^{-1}T^{\prime}_{0}P=\begin{pmatrix}H_{11}&H_{12}\\ \Gamma&H_{22}\end{pmatrix}.$$

In the determinant of $P^{-1}T_{\varepsilon}P$, the two lower rows are $O(\varepsilon)$. The coefficient of $\varepsilon^{2}$ uses the two upper-right identity entries and the lower-left block $\varepsilon\Gamma$, with positive sign. This proves (39), independently of higher output coefficients. For $\varepsilon=\zeta^{2}$ and $D_{\zeta}=\operatorname{diag}(I_{2},\zeta I_{2})$,

$$\zeta^{-1}D_{\zeta}^{-1}P^{-1}T_{\zeta^{2}}PD_{\zeta}=\begin{pmatrix}\zeta H_{11}+O(\zeta^{3})&I_{2}+O(\zeta^{2})\\ \Gamma+O(\zeta^{2})&\zeta H_{22}+O(\zeta^{3})\end{pmatrix}.$$

Each block extends holomorphically to $\zeta=0$. Its limiting characteristic polynomial is $\det(w^{2}I_{2}-\Gamma)$. Continuity of polynomial roots gives the limiting multiset $\{\sqrt{\gamma_{1}},-\sqrt{\gamma_{1}},\sqrt{\gamma_{2}},-\sqrt{\gamma_{2}}\}$, proving (40). The opening ramification argument gives the claimed local parametrizations even when the eigenvalues of $\Gamma$ repeat; no simplicity or stronger remainder is assumed here.

For the nilpotent-input specialization, Lemma 2.1 forces both input ranks to be three. Thus both adjugates are nonzero and (41) is a nonempty Zariski-open condition. The exact determinant factorization gives $\det T_{\varepsilon}=\kappa_{4}(X)\varepsilon^{2}+O(\varepsilon^{3})$, so comparison with (39) proves the coefficient identity. The nonzero input determinant derivatives give punctured invertibility. Alternatively, $T_{\varepsilon}^{2}=O(\varepsilon)$ bounds every root above by a multiple of $|\varepsilon|^{1/2}$; dividing the determinant lower bound by the other three upper bounds gives the corresponding lower bound for each root. ∎

The square-zero hypothesis in the fixed-coupling assertion is essential: $N=C=I$ gives $\nu=I/2$ and $L(X,-X)=0$ for every $X$, but neither ordered alternative holds. For a restricted space $\mathcal{L}$ of allowed raw first derivatives, full cancellation is exactly

$$\mathcal{L}\subseteq\ker\bigl((X,Y)\mapsto\Gamma(X,Y)\bigr).$$

At an affine fixed-coupling path, all later output coefficients are fixed by $X$. For general analytic paths with prescribed first derivative, finer rate questions also involve the variable higher input coefficients. The scalar identity of Proposition 4.2 and universal full cancellation are distinct: the direct sums above constrain the full coefficient at type $[2^{r},1^{r}]$, although for $r\geq 2$ this is not type $[m-1,1]$.

###### Example 5.10 (Square-root splitting for a rank-two residue).

In $M_{4}(\mathbb{C})$ let

$$N=E_{12}+E_{23}+E_{34},\qquad C=E_{21}+E_{14}+E_{43},\qquad X=E_{32}+E_{41}.$$

Both inputs are regular nilpotents of index four. Their sum has determinant $1$, and

$$(N+C)^{-1}=\begin{pmatrix}0&1&0&-1\\ 1&0&-1&0\\ 0&0&0&1\\ 0&0&1&0\end{pmatrix}.$$

Multiplication gives $\nu=E_{14}+E_{23}$, of type $[2,2]$. For the fixed-coupling path,

$$T_{\varepsilon}=\left[\begin{matrix}0&\varepsilon&0&1\\ -\varepsilon&0&1&0\\ 0&\varepsilon\left(\varepsilon-1\right)&0&\varepsilon\\ \varepsilon\left(\varepsilon+1\right)&0&-\varepsilon&0\end{matrix}\right]$$

is obtained directly from $(N+\varepsilon X)(N+C)^{-1}(C-\varepsilon X)$; the invariant calculation is

$$\det(\lambda I-T_{\varepsilon})=\lambda^{4}-\varepsilon^{2},\qquad\det(N+\varepsilon X)=-\varepsilon,\quad\det(C-\varepsilon X)=\varepsilon.$$

Thus all four output eigenvalues have leading exponent $1/2$, although the limiting residue is square-zero. These identities follow by direct multiplication and determinant expansion. Adjoining a scalar core as in Section 6 and choosing the canonical Drazin inverse coordinates gives a limiting nonzero proper core and classical nearby configurations with core $I$. This example shows that the three-dimensional two-thirds bound does not extend to all rank-two square-zero residues. It also distinguishes scalar trace cancellation from vanishing of the full leading coefficient. With

$$V=(e_{1},e_{2}),\qquad W=\begin{pmatrix}e_{4}^{T}\\ e_{3}^{T}\end{pmatrix},\qquad\nu=VW,\qquad WV=0,$$

the derivative $H=T^{\prime}_{0}$ satisfies

$$WHV=\begin{pmatrix}1&0\\ 0&-1\end{pmatrix},\qquad\operatorname{tr}(\nu H)=\operatorname{tr}(WHV)=0.$$

The full two-by-two coefficient is nonzero despite its zero trace for this direction. For an arbitrary affine fixed-coupling direction $X$ at the same base, direct substitution gives

$$\Gamma(X,0)=\operatorname{diag}(X_{41},-X_{32}),\qquad\kappa_{4}(X)=-X_{32}X_{41},\qquad\operatorname{tr}(\nu H(X,0))=X_{41}-X_{32}.$$

Thus trace cancellation here is direction-specific, whereas $\operatorname{tr}(\nu^{2}H)=0$ is vacuous. Proposition 2.2 and this example realize, respectively, the extremal type $[m-1,1]$ in every $m\geq 2$ and type $[2,2]$ in dimension four. Theorem 3.1 gives all nilpotent types allowed by the rank bound in every dimension. Proposition 5.9 shows that the square-root modulus law here is generic among fixed-coupling directions at every rank-two square-zero base with nilpotent inputs in dimension four.

### 5.4. Exceptional affine directions

The exceptional bound in Theorem 5.2 can be refined by a finite calculation when the input path is affine with fixed sum. The resulting coefficient loci separate this calculation from the geometric question retained in Problem 8.1.

###### Proposition 5.11 (A finite coefficient criterion for affine rates).

Let $N,C\in M_{3}(\mathbb{C})$ be nilpotent with invertible sum, put $\beta=(N+C)^{-1}$, and assume that $\nu=N\beta C$ is nonzero and nilpotent. For $X\in M_{3}(\mathbb{C})$ with $\kappa(X)=0$, set

$$\begin{gathered}T_{\varepsilon}=(N+\varepsilon X)\beta(C-\varepsilon X)=\nu+\varepsilon H-\varepsilon^{2}K,\\ H=X-X\beta N-N\beta X,\qquad K=X\beta X.\end{gathered}$$

Write $\tau=\operatorname{tr}H$, $\sigma=\operatorname{tr}K$, and

$$\displaystyle u_{N} \displaystyle=\operatorname{tr}(\operatorname{adj}(N)X), \displaystyle v_{N} \displaystyle=\operatorname{tr}(\operatorname{adj}(X)N),$$

$$\displaystyle u_{C} \displaystyle=\operatorname{tr}(\operatorname{adj}(C)X), \displaystyle v_{C} \displaystyle=\operatorname{tr}(\operatorname{adj}(X)C), \displaystyle d \displaystyle=\det X.$$

Then $\chi_{T_{\varepsilon}}(\lambda)=\lambda^{3}+A(\varepsilon)\lambda^{2}+B(\varepsilon)\lambda+D(\varepsilon)$, where

$$\displaystyle A(\varepsilon) \displaystyle=-\tau\varepsilon+\sigma\varepsilon^{2},$$

$$\displaystyle B(\varepsilon) \displaystyle=\left(\frac{\tau^{2}-\operatorname{tr}(H^{2})}{2}+\operatorname{tr}(\nu K)\right)\varepsilon^{2}+\bigl(\operatorname{tr}(HK)-\tau\sigma\bigr)\varepsilon^{3}+\frac{\sigma^{2}-\operatorname{tr}(K^{2})}{2}\varepsilon^{4},$$

$$\displaystyle D(\varepsilon) \displaystyle=\det(\beta)\varepsilon^{2}(u_{N}+\varepsilon v_{N}+\varepsilon^{2}d)(u_{C}-\varepsilon v_{C}+\varepsilon^{2}d).$$

Give an identically zero polynomial order $\infty$. Then

$$\operatorname{ord}_{0}A\in\{1,2,\infty\},\qquad\operatorname{ord}_{0}B\in\{2,3,4,\infty\},\qquad\operatorname{ord}_{0}D\in\{3,4,5,6,\infty\}.$$

The negative slopes of the lower convex hull of the finite points

$$(3,0),\quad(2,\operatorname{ord}_{0}A),\quad(1,\operatorname{ord}_{0}B),\quad(0,\operatorname{ord}_{0}D)$$

are the orders of the branches that are not identically zero, with multiplicities equal to the horizontal edge lengths. If $k$ is the smallest power of $\lambda$ whose coefficient is not identically zero in $\varepsilon$, exactly $k$ branches are identically zero.

For a specified complex linear space $L$ with $\kappa|_{L}=0$, the triples of coefficient orders define a finite partition of $L$ into locally closed loci. There are at most $60$ formal valuation triples before dependencies are imposed. On a nonempty Zariski-open dense subset of $L$, each coefficient order is the least power of $\varepsilon$ whose coefficient is not identically zero on $L$, or $\infty$ if none exists.

###### Proof.

Put $a_{\varepsilon}=N+\varepsilon X$. Expanding $a_{\varepsilon}-a_{\varepsilon}\beta a_{\varepsilon}$ in the displayed order gives the formula for $T_{\varepsilon}$. By Theorem 4.4, $\nu^{2}=0$ and $\operatorname{tr}(\nu H)=0$. Substitution in

$$A=-\operatorname{tr}T_{\varepsilon},\qquad B=\tfrac{1}{2}\bigl((\operatorname{tr}T_{\varepsilon})^{2}-\operatorname{tr}(T_{\varepsilon}^{2})\bigr)$$

gives the displayed expressions. Determinant multilinearity gives

$$\displaystyle\det(N+\varepsilon X) \displaystyle=\varepsilon(u_{N}+\varepsilon v_{N}+\varepsilon^{2}d),$$

$$\displaystyle\det(C-\varepsilon X) \displaystyle=-\varepsilon(u_{C}-\varepsilon v_{C}+\varepsilon^{2}d).$$

Since $D=-\det T_{\varepsilon}$, the determinant factorization (23) proves the formula for $D$. Its quadratic coefficient is $-\kappa(X)=0$, giving the stated order ranges.

Use the ramified factorization established at the start of this section. After $\varepsilon=\zeta^{r}$, discard the identically zero branches and write each remaining branch as $c_{j}\zeta^{n_{j}}+\cdots$, with $c_{j}\neq 0$ and the $n_{j}$ in nondecreasing order. Each characteristic coefficient is an elementary symmetric sum of branch products. Its order is at least the sum of the corresponding smallest $n_{j}$. At each boundary between groups of equal orders, the least-order product is unique and nonzero. These boundary points therefore lie on the lower convex hull; cancellation within a group can only raise intermediate points. Dividing the orders by $r$ proves the slope rule, including repeated leading roots. Factoring out the largest common power $\lambda^{k}$ proves the assertion about permanent zero branches.

All displayed coefficients are polynomial functions of $X$ for the fixed base. A coefficient order is specified by vanishing of its preceding coefficients and nonvanishing of its first coefficient, or vanishing of them all for order $\infty$. This gives locally closed loci and at most $3\cdot 4\cdot 5=60$ formal triples. The first coefficient of each polynomial that is not identically zero on $L$ can be simultaneously nonzero: their product is nonzero in the domain $\mathbb{C}[L]$. Its nonvanishing set proves the generic assertion. ∎

The $60$ formal triples need not all occur, and distinct triples can have the same lower hull. The generic assertion is relative to $L$; for a reducible algebraic direction set contained in $\{\kappa=0\}$ it applies separately to its irreducible components.

###### Corollary 5.12 (Sharp bounds on exceptional affine gaps).

Under the hypotheses and notation of Proposition 5.11, let $k$ be the number of identically zero eigenvalue branches, counted with multiplicity. Every other branch has order at least $1$ and at most $5/2$ if $k=0$, at most $3$ if $k=1$, and at most $2$ if $k=2$. Thus, if $k\leq 2$, there are constants $c,\delta>0$, depending on the fixed path, such that

$$\operatorname{gap}(T_{\varepsilon})\geq c|\varepsilon|^{3},\qquad 0<|\varepsilon|<\delta.$$

The exponent $3$ is optimal over this class, and $5/2$ is optimal for the largest branch order in the subclass $k=0$. If $k=3$, the gap is $+\infty$. Moreover, when $D\not\equiv 0$, the coefficients satisfy

$$\operatorname{ord}_{0}B\geq\operatorname{ord}_{0}D-2,$$

with the convention $\operatorname{ord}_{0}0=\infty$.

###### Proof.

Theorem 5.2 gives order at least $1$ for every moving branch. If $k=1$, the two moving orders sum to $\operatorname{ord}_{0}B\leq 4$, so each is at most $3$. If $k=2$, the sole moving order is $\operatorname{ord}_{0}A\leq 2$. If $k=3$, there is no nonzero eigenvalue.

Suppose now that $k=0$, equivalently $D\not\equiv 0$. Put $U_{\varepsilon}=N+\varepsilon X$ and $V_{\varepsilon}=C-\varepsilon X$. The determinant factorization shows that both input determinants are nonzero polynomials. Each vanishes at zero and has degree at most three. On a sufficiently small punctured disk both inputs and $T_{\varepsilon}$ are therefore invertible, and ordered inversion gives

$$T_{\varepsilon}^{-1}=V_{\varepsilon}^{-1}(U_{\varepsilon}+V_{\varepsilon})U_{\varepsilon}^{-1}=V_{\varepsilon}^{-1}+U_{\varepsilon}^{-1}.$$

For a nilpotent $3\times 3$ matrix $M$, $\operatorname{tr}(\operatorname{adj}M)=0$. Consequently $\operatorname{tr}(\operatorname{adj}U_{\varepsilon})$ and $\operatorname{tr}(\operatorname{adj}V_{\varepsilon})$ are $O(|\varepsilon|)$. Dividing by their respective determinants, each of order at most three, yields

$$\operatorname{tr}(T_{\varepsilon}^{-1})=O(|\varepsilon|^{-2}).$$

After a common ramification, order the three branch orders as $1\leq s_{1}\leq s_{2}\leq s_{3}$. They sum to $\operatorname{ord}_{0}D\leq 6$. If $s_{3}>s_{2}$, the reciprocal of the third branch is the unique term of largest pole order in $\operatorname{tr}(T_{\varepsilon}^{-1})$, so its nonzero leading term cannot cancel; hence $s_{3}\leq 2$. If $s_{3}=s_{2}$, then $2s_{3}+s_{1}\leq 6$, whence $s_{3}\leq 5/2$. The identity $B=\det(T_{\varepsilon})\operatorname{tr}(T_{\varepsilon}^{-1})$ also proves (44).

Every moving branch has a convergent ramified expansion with a nonzero leading coefficient. Taking a common sufficiently small disk and the minimum of finitely many positive lower constants therefore proves (43), since all moving orders are at most $3$. This holds for complex parameters. The canonical example in Remark 5.8 has orders $[1,5/2,5/2]$ and no permanent zero, proving sharpness for $k=0$. Example 5.13 below has gap asymptotic to $4|\varepsilon|^{3}$, proving optimality of the cubic bound over the whole exceptional affine class. ∎

These conclusions concern affine fixed-sum input paths. General analytic input paths with unrestricted higher coefficients are outside their scope.

###### Example 5.13 (An exceptional affine path with cubic gap).

Take

$$N=E_{12}+E_{23},\qquad C=E_{12}+E_{31},\qquad X=\operatorname{diag}(1,2,0)+E_{13}.$$

Both base inputs have index three, $\det(N+C)=2$ and $\nu=E_{12}/2$. Here $\kappa(X)=0$, and direct multiplication gives

$$\begin{gathered}T_{\varepsilon}=\begin{pmatrix}\varepsilon/2&1/2-2\varepsilon^{2}&-\varepsilon/2\\ -\varepsilon^{2}&-\varepsilon&-\varepsilon^{2}\\ 0&0&0\end{pmatrix},\\ \chi_{T_{\varepsilon}}(\lambda)=\lambda(\lambda^{2}+\varepsilon\lambda/2-2\varepsilon^{4}).\end{gathered}$$

There is one permanent zero branch. The other two are

$$\frac{\varepsilon}{4}\bigl(-1\pm\sqrt{1+32\varepsilon^{2}}\bigr),$$

using the analytic square root equal to $1$ at zero. They have expansions $-\varepsilon/2-4\varepsilon^{3}+O(\varepsilon^{5})$ and $4\varepsilon^{3}+O(\varepsilon^{5})$. Consequently

$$\max_{j}|\lambda_{j}(\varepsilon)|\sim|\varepsilon|/2,\qquad\operatorname{gap}(T_{\varepsilon})\sim 4|\varepsilon|^{3}.$$

This attains the cubic bound in Corollary 5.12 over the whole exceptional affine class, as well as the upper order $3$ in the subclass with one permanent zero. The input determinants are $\det(N+\varepsilon X)=0$ and $\det(C-\varepsilon X)=-2\varepsilon^{2}$. The path has fixed invertible sum but does not retain nilpotence of its inputs. The output remains singular; its gap excludes the permanent zero.

## 6. Coefficient algebras and Hua configurations

### 6.1. Coefficient-ring realization and Banach spectra

We now allow coefficients in a unital ring. The construction gives inputs of index exactly three and, in the Banach setting, prescribed spectra after matrix amplification.

###### Theorem 6.1 (Realization over a coefficient algebra).

Let $\mathcal{K}$ be a nonzero unital ring in which $2=1+1$ is invertible, and let $Q\in\mathcal{K}$. In $M_{3}(\mathcal{K})$ put

$$N=\begin{pmatrix}0&1&0\\ 0&0&1\\ 0&0&0\end{pmatrix},\qquad C_{Q}=\begin{pmatrix}-Q&1&0\\ -Q^{2}&Q&0\\ 1&0&0\end{pmatrix}.$$

Both inputs are nilpotent of index exactly three. Their sum is invertible, with

$$(N+C_{Q})^{-1}=\begin{pmatrix}0&0&1\\ \tfrac{1}{2}&0&\tfrac{Q}{2}\\ -\tfrac{Q}{2}&1&\tfrac{Q^{2}}{2}\end{pmatrix},$$

and their residue is

$$R_{Q}=\mathcal{P}(N,C_{Q})=\frac{1}{2}\begin{pmatrix}0&1&0\\ 0&Q&0\\ 0&0&0\end{pmatrix}.$$

Every $R_{Q}$ has the same square-zero reflexive inverse $G=2E_{21}$:

$$R_{Q}GR_{Q}=R_{Q},\qquad GR_{Q}G=G,\qquad G^{2}=0.$$

This inverse does not commute with $R_{Q}$. If $\mathcal{K}$ is a complex unital Banach algebra, the spectrum of $R_{Q}$ in $M_{3}(\mathcal{K})$ is

$$\sigma(R_{Q})=\{0\}\cup\tfrac{1}{2}\sigma_{\mathcal{K}}(Q).$$

###### Proof.

Here $1$ in a matrix entry denotes the unit of $\mathcal{K}$. We have $N^{2}=E_{13}\neq 0$, $N^{3}=0$, and

$$C_{Q}^{2}=\begin{pmatrix}0&0&0\\ 0&0&0\\ -Q&1&0\end{pmatrix}\neq 0,\qquad C_{Q}^{3}=0.$$

The entries $1$ are nonzero because $\mathcal{K}$ is nonzero. Multiplying the matrix in (46) by

$$N+C_{Q}=\begin{pmatrix}-Q&2&0\\ -Q^{2}&Q&1\\ 1&0&0\end{pmatrix}$$

in either order gives $I_{3}$. Multiplication by $N$ on the left and $C_{Q}$ on the right gives (47). These identities use only powers of $Q$ and scalar entries, so no commutativity assumption on $\mathcal{K}$ is needed.

For $G=2E_{21}$, direct multiplication gives

$$R_{Q}G=E_{11}+QE_{21},\qquad GR_{Q}=E_{22}.$$

These ordered products give the stated reflexive identities, and $G^{2}=0$. The products differ because $\mathcal{K}$ is nonzero, proving noncommutation. No commutativity of $\mathcal{K}$ is required.

Now suppose that $\mathcal{K}$ is a complex unital Banach algebra. For $\lambda\neq 0$ there is the exact factorization

$$\lambda I_{3}-R_{Q}=\operatorname{diag}(\lambda,\lambda-Q/2,\lambda)\left(I_{3}-\frac{1}{2\lambda}E_{12}\right).$$

The second factor is a unit, with inverse $I_{3}+E_{12}/(2\lambda)$. A diagonal matrix is invertible exactly when its diagonal entries are invertible: the corresponding diagonal entries of any two-sided inverse provide both inverses of each entry. Thus, for $\lambda\neq 0$, the left side of (49) is invertible exactly when $\lambda-Q/2$ is invertible in $\mathcal{K}$.

At zero, $R_{Q}E_{11}=0$ and $E_{11}\neq 0$, so $R_{Q}$ cannot be invertible. This proves (48), including its added zero. The argument uses the displayed factorization, not a converse inferred from upper triangularity with operator entries. ∎

The construction realizes a scaled spectrum after matrix amplification. It does not prescribe an arbitrary output matrix in the same fixed dimension as $Q$.

In dimension three, Theorem 3.1 says that all residues are precisely the matrices of rank at most one; their nilpotent members are zero and the nonzero rank-one nilpotents. The scalar specialization of Theorem 6.1 gives a short explicit realization of every nonzero rank-one similarity class:

$$R_{x}=\tfrac{1}{2}E_{12}+\tfrac{x}{2}E_{22},\qquad R_{x}^{2}=\tfrac{x}{2}R_{x}\qquad(x\in\mathbb{C}).$$

Here $C_{x}=(I+xE_{21})C_{0}(I-xE_{21})$ and $\sigma(R_{x})=\{0,x/2\}$. Both input indices are three for every $x$. At $x=0$, $R_{x}$ is nonzero nilpotent; at $x=2\lambda$ it has prescribed nonzero trace $\lambda$. Indeed every rank-one matrix $R=uv^{T}$ satisfies $R^{2}=(\operatorname{tr}R)R$. If $\operatorname{tr}R=\lambda\neq 0$, its minimal polynomial divides $z(z-\lambda)$, so it is similar to $\operatorname{diag}(\lambda,0,0)$. If its trace is zero, its Jordan type is $[2,1]$, so it is similar to $E_{12}$. Simultaneous conjugation of the inputs conjugates their residue. Zero is also obtained directly from $N=E_{12}$ and $C=E_{23}+E_{31}$: their sum is an invertible cycle and their parallel sum is zero.

In a complex Banach algebra, $x$ is quasinilpotent when $\rho(x)=0$. Its generalized Drazin inverse is the unique $y$ satisfying $xy=yx$, $yxy=y$, and quasinilpotence of $x-x^{2}y$. It exists exactly when zero is not an accumulation point of $\sigma(x)$ [9, Theorems 3.1, 4.2 and 4.3]. A finite Drazin inverse has a nilpotent remainder instead. A quasinilpotent element has generalized Drazin inverse zero, and has a finite Drazin inverse exactly when it is nilpotent. These are Banach-algebra assertions; the spectrum in (48) is taken in the specified unital algebra.

The following boundary instances also appear in [8, Example 7.4]; we retain their verification from the general construction.

###### Example 6.2 (Quasinilpotence and accumulation at zero).

Two choices of $Q$ in Theorem 6.1 separate the possible output regimes.

First take the Volterra operator $V$ on $C[0,1]$, defined by $(Vf)(r)=\int_{0}^{r}f(u)\,du$, in the Banach algebra of bounded operators on that space. Repeated integration gives

$$(V^{k}f)(r)=\frac{1}{(k-1)!}\int_{0}^{r}(r-u)^{k-1}f(u)\,du\quad(k\geq 1).$$

Hence $\|V^{k}\|=1/k!$, with equality on the constant function one, and $V^{k}\neq 0$ for every $k$. Direct induction gives

$$R_{V}^{j}=2^{-j}\begin{pmatrix}0&V^{j-1}&0\\ 0&V^{j}&0\\ 0&0&0\end{pmatrix}\quad(j\geq 1),\qquad V^{0}=I.$$

Every such power is nonzero, whereas its root norm tends to zero by the factorial estimate. Thus $R_{V}$ is quasinilpotent and not nilpotent. Its generalized Drazin inverse is zero, but it has no finite Drazin inverse, although both original inputs have index three.

Second let $Q$ act on $\ell^{2}$ diagonally by $Qe_{n}=(2/n)e_{n}$. Its spectrum is $\{0\}\cup\{2/n:n\geq 1\}$. Indeed each $2/n$ is an eigenvalue; $Q$ is not invertible because $\|Qe_{n}\|\to 0$; and outside this closed set the diagonal reciprocals of $\lambda-Q$ are uniformly bounded and define its inverse. Equation (48) now gives

$$\sigma(R_{Q})=\{0\}\cup\{1/n:n\geq 1\}.$$

Zero is an accumulation point, so $R_{Q}$ has no generalized Drazin inverse. Quasinilpotent nonnilpotent residues have no finite-dimensional matrix instance, since a complex matrix with spectrum $\{0\}$ is nilpotent by Cayley–Hamilton.

Both Banach examples above have the bounded square-zero reflexive inverse $G=2E_{21}$ from Theorem 6.1. The Volterra residue has no finite Drazin inverse, while the diagonal example has no Banach generalized Drazin inverse.

### 6.2. Common-core completion and finite matrix outputs

For the connection with Hua inversion, selected outer-inverse data satisfy

$$a^{\prime}aa^{\prime}=a^{\prime},\quad aa^{\prime}=a^{\prime}a=p,\qquad c^{\prime}cc^{\prime}=c^{\prime},\quad cc^{\prime}=c^{\prime}c=r.$$

Each selected outer inverse commutes with its own input, and $p,r$ are the resulting core idempotents. The element intertwining condition is $pb=br$. An augmented tuple includes these selected inverse coordinates as well as the raw inputs.

For complex matrices, also require $b\in GL_{n}(\mathbb{C})$, $a+c=b^{-1}$ and nilpotent input remainders $n_{a}=a(I-p)$, $n_{c}=c(I-r)$. Together with $pb=br$, these conditions define the finite-Drazin Hua configurations used below; then $a^{\prime}=a^{\mathrm{D}}$ and $c^{\prime}=c^{\mathrm{D}}$. This is the convention of [8, Definition 2.1 and Notation 2.3]. The following common-core construction is also valid in a unital ring.

The preceding constructions can be completed by an invertible core. Let $\mathcal{A}$ be a unital ring, let $e\in\mathcal{A}$ be an idempotent, and put $f=1-e$. Take units $A_{0},C_{0},A_{0}+C_{0}$ in $e\mathcal{A}e$ and nilpotent elements $N,C\in f\mathcal{A}f$ whose sum is a unit of that corner. All inverses in the next display are taken in their indicated corners. Set

$$\displaystyle a \displaystyle=A_{0}+N, \displaystyle c \displaystyle=C_{0}+C, \displaystyle b \displaystyle=(A_{0}+C_{0})^{-1}_{e\mathcal{A}e}+\beta,$$

$$\displaystyle a^{\prime} \displaystyle=(A_{0})^{-1}_{e\mathcal{A}e}, \displaystyle c^{\prime} \displaystyle=(C_{0})^{-1}_{e\mathcal{A}e}, \displaystyle\beta \displaystyle=(N+C)^{-1}_{f\mathcal{A}f}.$$

Products between the two corners vanish. Thus $a+c=b^{-1}$, $a^{\prime}aa^{\prime}=a^{\prime}$, $c^{\prime}cc^{\prime}=c^{\prime}$, and $aa^{\prime}=a^{\prime}a=cc^{\prime}=c^{\prime}c=e$. Thus $a^{\prime}$ commutes with $a$ and $c^{\prime}$ with $c$, each is an outer inverse of its input, and $p=r=e$. Since $eb=be$, the element intertwining condition $pb=br$ holds. The input remainders are

$$n_{a}=a-aa^{\prime}a=N,\qquad n_{c}=c-cc^{\prime}c=C.$$

The Hua output and its prescribed core inverse are

$$t=a-aba=T_{\rm core}+\nu,\qquad T_{\rm core}=A_{0}(A_{0}+C_{0})^{-1}_{e\mathcal{A}e}C_{0},\qquad s=a^{\prime}+c^{\prime}.$$

Indeed $T_{\rm core}^{-1}=C_{0}^{-1}(A_{0}+C_{0})A_{0}^{-1}=C_{0}^{-1}+A_{0}^{-1}$, and the complementary block is (2). In particular $ts=st=e$, $sts=s$, and $t-t^{2}s=\nu$. This verifies the completion directly. We allow $e=0$; the zero corner has its own unit zero. In the Banach setting its corner spectrum is empty, with distance $+\infty$ from zero.

For a scalar core choose $\alpha,\gamma\in\mathbb{C}\setminus\{0\}$ with $\alpha+\gamma\neq 0$. In $\mathbb{C}\oplus B$, any nilpotent pair $N,C\in B$ with invertible sum gives

$$\displaystyle a \displaystyle=\alpha\oplus N, \displaystyle c \displaystyle=\gamma\oplus C, \displaystyle b \displaystyle=(\alpha+\gamma)^{-1}\oplus(N+C)^{-1},$$

$$\displaystyle e \displaystyle=1\oplus 0, \displaystyle t \displaystyle=\frac{\alpha\gamma}{\alpha+\gamma}\oplus\nu, \displaystyle s \displaystyle=(\alpha^{-1}+\gamma^{-1})\oplus 0.$$

For coupled data with common core idempotent $e$, we use *classical* for $e=1$ and *nondegenerate* for $0\neq e\neq 1$. The scalar-core completion above is nondegenerate when $B\neq 0$. For nilpotent $\nu$, $s=t^{\mathrm{D}}$; when $B\neq 0$, the index of $t$ is the nilpotency index of $\nu$. If $B=0$, then $t$ is a unit and its Drazin index is zero. In the Banach setting, $s=t^{\mathrm{gd}}$ exactly when $\nu$ is quasinilpotent; the mere existence of an output generalized Drazin inverse is a different question. These conclusions follow directly from $t-t^{2}s=\nu$ and the displayed block decomposition, or from [8, Theorems 5.2 and 5.4].

The unit scalar-core instances $\alpha=\gamma=1$ below also appear in [8, Examples 7.1–7.3]; we retain the full parameter families.

###### Example 6.3 (Scalar-core families).

Taking $B=M_{2}(\mathbb{C})$, $N=E_{12}$ and $C=E_{21}$ in (52) gives

$$a=\alpha E_{11}+E_{23},\quad c=\gamma E_{11}+E_{32},\quad t=\frac{\alpha\gamma}{\alpha+\gamma}E_{11}.$$

The completed inputs $a,c$ both have finite Drazin index two, $\nu=0$, and $t^{\#}=s$. The remainders do not commute; also $abe_{2}=e_{2}$ while $bae_{2}=0$, so the inputs do not commute with the coupling unit.

Taking instead the $Q=0$ pair from (45) in $B=M_{3}(\mathbb{C})$ gives, in $M_{4}(\mathbb{C})$,

$$a=\alpha E_{11}+E_{23}+E_{34},\qquad c=\gamma E_{11}+E_{23}+E_{42},$$

$$b=(\alpha+\gamma)^{-1}E_{11}+\tfrac{1}{2}E_{32}+E_{43}+E_{24},\qquad t=\frac{\alpha\gamma}{\alpha+\gamma}E_{11}+\tfrac{1}{2}E_{23}.$$

Here $a,c$ both have finite Drazin index three, while $t$ has finite Drazin index two and $t^{\mathrm{D}}=s$; in particular, $t$ has no group inverse. These formulas also hold over $\mathbb{Q}$ for rational $\alpha,\gamma$ satisfying the same nonvanishing conditions. At $\alpha=\gamma=1$, the resolvent is

$$(\lambda-t)^{-1}=(\lambda-\tfrac{1}{2})^{-1}E_{11}+\lambda^{-1}(I-E_{11})+\tfrac{1}{2}\lambda^{-2}E_{23},$$

with a double pole at zero. Omitting the scalar core gives the fully degenerate ($e=0$) $M_{3}(\mathbb{C})$ pair with $\nu=E_{12}/2$. Finally, adjoining the scalar core to the two pairs in Example 6.2 preserves their residual spectral behavior in nondegenerate configurations.

###### Remark 6.4 (Dimension and noncommutativity).

Two commuting nilpotents cannot have invertible sum in a nonzero corner, because their sum is nilpotent by the binomial expansion. More generally the common-idempotent ring configurations of [8, Proposition 6.4] have no nonzero commutative complementary corner when the input remainders are Harte-quasinilpotent. Here that term means that $1+qy$ is invertible for every $y$ commuting with $q$. To see the obstruction directly in the corner, if $u=q_{1}+q_{2}$ is a unit and the summands commute, then $u^{-1}$ commutes with them. Quasinilpotence makes $1-q_{1}u^{-1}=q_{2}u^{-1}$ a unit, and hence makes $q_{2}$ a unit, impossible in a nonzero ring. Compression preserves this quasinilpotence for a remainder $q$ commuting with $f$, as in [8, Lemma 6.1]. Indeed, if $y\in f\mathcal{A}f$ commutes with $fqf$, it commutes with $q$. The unit $1+qy$ commutes with $f$, so its $f$-corner $f+(fqf)y$ is a unit in $f\mathcal{A}f$.

Consequently, for complex matrix configurations with quasinilpotent input remainders, the common core cannot have corank one. In $M_{2}(\mathbb{C})$ it is either $e=0$ or $e=I$; if $e=0$, the outer equations force $a^{\prime}=c^{\prime}=0$. Coexistence of core and complement requires total dimension at least three, and the first family in Example 6.3 attains that dimension.

Every quasinilpotent matrix in $M_{2}(\mathbb{C})$ is square-zero. Proposition 2.3 therefore forces a zero residue in a two-dimensional complementary corner. A nonzero nilpotent residue needs complementary dimension at least three, and a nondegenerate such configuration needs total dimension at least four, attained by the second family above. The assumption $0\neq e\neq I$ is essential for the total-dimension bound: the fully degenerate pair already has nonzero residue in dimension three.

###### Corollary 6.5 (Finite-dimensional Hua outputs).

Let $n\geq 1$ and $T\in M_{n}(\mathbb{C})$. The matrix $T$ is the output of a finite-Drazin Hua configuration if and only if $\dim\ker T\neq 1$. Here the common core may be $0$ or $I$; the assertion ranges over all such configurations, without prescribing a core.

###### Proof.

The common-core reduction is proved in [8, Theorems 2.5 and 3.2]; we give a direct matrix argument. Set $d=bcb^{-1}$ and $d^{\prime}=bc^{\prime}b^{-1}$. Since $pb=br$, one has $dd^{\prime}=d^{\prime}d=brb^{-1}=p$. Relative to $p\mathbb{C}^{n}\oplus(I-p)\mathbb{C}^{n}$, write $a=a_{+}\oplus a_{-}$ and $d=d_{+}\oplus d_{-}$. The plus blocks are invertible, with inverses supplied by $a^{\prime}$ and $d^{\prime}$, and the minus blocks are nilpotent. For $d_{-}$ this follows from $d(I-p)=bc(I-r)b^{-1}$, without assuming $bp=pb$. The off-diagonal blocks of $ba+db=b(a+c)=I$ satisfy

$$d_{+}b_{+-}+b_{+-}a_{-}=0,\qquad b_{-+}a_{+}+d_{-}b_{-+}=0.$$

Ordered iteration gives

$$b_{+-}=(-d_{+}^{-1})^{j}b_{+-}a_{-}^{j}=0,\qquad b_{-+}=(-d_{-})^{k}b_{-+}a_{+}^{-k}=0$$

for sufficiently large $j,k$. Hence $bp=pb$, and $pb=br$ now implies $p=r=e$. Thus $a,c,b$ are block diagonal for the common core. The two block sums are invertible because $a+c=b^{-1}$. Writing $m=\dim\ker e$, $N=a_{-}$ and $C=c_{-}$ gives, after the corresponding simultaneous similarity,

$$\begin{gathered}t=T_{\rm core}\oplus\nu,\qquad\nu=N(N+C)^{-1}C,\\ T_{\rm core}=a_{+}(a_{+}+c_{+})^{-1}c_{+}\in GL_{n-m}(\mathbb{C}).\end{gathered}$$

Indeed $T_{\rm core}^{-1}=c_{+}^{-1}+a_{+}^{-1}$, and $N,C$ are nilpotent. The core or complementary summand is allowed to be absent. If $m=0$, then $t$ is invertible. If $m>0$, Lemma 2.1 gives

$$\dim\ker t=\dim\ker\nu=\dim\ker N+\dim\ker C\geq 2.$$

In particular, a one-dimensional complementary summand cannot occur.

Conversely, if $T$ is invertible, take

$$a=c=2T,\qquad b=(4T)^{-1},\qquad a^{\prime}=c^{\prime}=(2T)^{-1}.$$

These data have $p=r=I$, zero input remainders and $a-aba=T$. If $\dim\ker T\geq 2$, Theorem 3.1 gives nilpotent $N,C$ with invertible sum and $T=N(N+C)^{-1}C$. Take $a=N$, $c=C$, $b=(N+C)^{-1}$ and $a^{\prime}=c^{\prime}=0$. These data have $p=r=0$, satisfy all the displayed conditions, and have output $T$. ∎

###### Corollary 6.6 (Generic failure of the zero-core candidate).

Let $m\geq 3$, and put

$$\mathcal{U}_{m}=\{(N,C)\in M_{m}(\mathbb{C})^{2}:N^{m}=C^{m}=0,\ \det(N+C)\neq 0\}.$$

The pairs for which $\mathcal{P}(N,C)$ is not nilpotent form a nonempty Zariski-open dense subset of $\mathcal{U}_{m}$. For the zero-core Hua configurations $a=N$, $c=C$, $b=(N+C)^{-1}$ and $a^{\prime}=c^{\prime}=0$, the candidate $s=0$ therefore fails to equal the output’s finite Drazin inverse on that subset. The output itself always has a finite Drazin inverse.

###### Proof.

Let $\mathcal{N}_{m}=\{A:A^{m}=0\}$, and let $\mathcal{O}_{m}$ be the similarity orbit of the regular nilpotent block $J_{m}$. In any nilpotent Jordan form, replace the missing superdiagonal entries between successive blocks by a parameter $z$. For $z\neq 0$ all chain weights are nonzero, so the resulting matrix is similar to $J_{m}$; at $z=0$ it is the original form. Conjugating and using the same parameter for both members of a pair gives

$$\mathcal{N}_{m}\times\mathcal{N}_{m}=\overline{\mathcal{O}_{m}\times\mathcal{O}_{m}}.$$

Indeed, a polynomial vanishing on the product orbit vanishes on each such path for all nonzero $z$, and hence at $z=0$. The product orbit is the image of the irreducible principal open set $GL_{m}(\mathbb{C})\times GL_{m}(\mathbb{C})$ in affine space under $(g,h)\mapsto(gJ_{m}g^{-1},hJ_{m}h^{-1})$. Its closure is therefore irreducible. Theorem 3.1 makes $\mathcal{U}_{m}$ a nonempty open subset, so it too is irreducible.

On $\mathcal{U}_{m}$, nilpotence of the parallel sum is equivalent to

$$\bigl(N\operatorname{adj}(N+C)C\bigr)^{m}=0,$$

which is a polynomial condition after the nonzero determinant of $N+C$ has been cleared. This relatively closed subset is proper: the rank-one nonnilpotent target $E_{11}$ is realizable when $m\geq 3$. Its complement is consequently nonempty, open and dense. Finally, [8, Theorem 5.2(c)] identifies success of the prescribed candidate exactly with nilpotence of the residue. Every finite complex matrix has a finite Drazin inverse by its Fitting decomposition, independently of that candidate condition. ∎

The density in Corollary 6.6 is in $\mathcal{U}_{m}$ as a whole; no density in every fixed input Jordan stratum, fixed-sum fibre or prescribed-core class is asserted.

### 6.3. Affine corner laws and separated clusters

For a complex unital Banach algebra, use the same definition of $\operatorname{gap}(x)$ with its algebra spectrum, and write $\rho(x)$ for the spectral radius. Spectra and spectral radii of complementary elements are taken in the indicated corner algebra.

The algebraic identities in Propositions 6.7 and 6.9 hold for common-core data in a unital ring; Proposition 6.8 additionally assumes a complex unital Banach algebra. We require the units $A_{0},C_{0},A_{0}+C_{0}$ in $e\mathcal{A}e$ and $N+C$ in $f\mathcal{A}f$, but do not require $N,C$ to be nilpotent. Put $n_{a}=N$, $n_{c}=C$, $\beta=(N+C)^{-1}_{f\mathcal{A}f}$, and let $T_{\rm core}$ be the core in (51). The corner equations used below follow from these units alone. In the ring setting, a derivative of these polynomial expressions means the coefficient of a central formal parameter; in matrix or Banach settings it is the usual derivative.

###### Proposition 6.7 (Canonical scalar-shift law).

For these common-core data, put $f=1-e$. For a central scalar $\varepsilon$, let $a_{\varepsilon}=a+\varepsilon f$ and $c_{\varepsilon}=c-\varepsilon f$, with $b$ fixed. Then $t_{\varepsilon}=a_{\varepsilon}-a_{\varepsilon}ba_{\varepsilon}$ has zero off-corner blocks, unchanged core block $T_{\rm core}$, and complementary block

$$ft_{\varepsilon}f=\nu+\varepsilon(n_{c}\beta-\beta n_{a})-\varepsilon^{2}\beta.$$

Moreover $n_{c}\beta=\beta n_{a}$ if and only if $n_{a}^{2}=n_{c}^{2}$.

###### Proof.

All limiting data commute with $e$, hence so do the perturbed inputs. In the complementary corner, whose unit is $f$,

$$(n_{a}+\varepsilon f)\beta(n_{c}-\varepsilon f)=\nu+\varepsilon(\beta n_{c}-n_{a}\beta)-\varepsilon^{2}\beta.$$

The two forms of the linear coefficient agree because $\beta(n_{a}+n_{c})=(n_{a}+n_{c})\beta=f$. Multiplying $n_{c}\beta=\beta n_{a}$ on both sides by $n_{a}+n_{c}$ gives $(n_{a}+n_{c})n_{c}=n_{a}(n_{a}+n_{c})$, which is equivalent to $n_{c}^{2}=n_{a}^{2}$. ∎

###### Proposition 6.8 (A quadratic gap family with zero limiting residue).

In the setting of Proposition 6.7, let the ambient algebra be a complex unital Banach algebra $\mathcal{A}$, with common idempotent $e$ and nonzero complementary corner $B=f\mathcal{A}f$, $f=1-e$. Suppose $\nu=0$ and $n_{a}^{2}=n_{c}^{2}$. Then $n_{a}^{2}=n_{c}^{2}=0$. For $\varepsilon\in\mathbb{C}\setminus\{0\}$, both perturbed inputs are invertible and

$$ft_{\varepsilon}f=-\varepsilon^{2}\beta,\qquad fs_{\varepsilon}f=-\varepsilon^{-2}(n_{a}+n_{c}),$$

where $s_{\varepsilon}=a_{\varepsilon}^{-1}+c_{\varepsilon}^{-1}=t_{\varepsilon}^{-1}$. For the full element,

$$\operatorname{gap}(t_{\varepsilon})=\min\left\{d(0,\sigma_{e\mathcal{A}e}(T_{\rm core})),\frac{|\varepsilon|^{2}}{\rho_{B}(n_{a}+n_{c})}\right\}.$$

The second term is the gap for sufficiently small nonzero $\varepsilon$. The zero-core convention makes the first term $+\infty$ if $e=0$.

###### Proof.

Write $N=n_{a},C=n_{c}$ in the complementary corner. Since $\nu=0$, $N=N\beta N$. The equality of the squares gives $\beta N=C\beta$, so

$$N=N\beta N=NC\beta,\qquad N(N+C)=NC.$$

Thus $N^{2}=0$, and $C^{2}=0$ follows. The shifted corner inputs have inverses $\varepsilon^{-1}f-\varepsilon^{-2}N$ and $-\varepsilon^{-1}f-\varepsilon^{-2}C$. Their core blocks are unchanged and invertible. Proposition 6.7 gives the output block, and summing the input inverses gives the inverse formula. Spectral splitting and $\sigma_{B}(\beta)=\{\lambda^{-1}:\lambda\in\sigma_{B}(N+C)\}$ prove the minimum formula. Since $N+C$ is invertible in a nonzero Banach algebra, its spectral radius is positive. ∎

###### Proposition 6.9 (First-order compression and its quantifier).

In a fixed complementary corner with unit $f$, put $P_{\ell}=n_{a}\beta$, $P_{r}=\beta n_{a}$. For direction $X$ and fixed $b$ the derivative of the complementary output is

$$DF_{(n_{a},\beta)}[X,0]=X(f-P_{r})-P_{\ell}X.$$

For one direction it equals $[X,P_{\ell}]$ if and only if $X(f-P_{r}-P_{\ell})=0$. It equals $[X,P_{\ell}]$ for every direction $X$ if and only if $P_{\ell}+P_{r}=f$.

###### Proof.

Differentiate $(n_{a}+\tau X)\beta(n_{c}-\tau X)$ and subtract $[X,P_{\ell}]$. The difference is $X(f-P_{r}-P_{\ell})$. For the universal implication choose $X=f$. ∎

The universal commutator identity is equivalent to $C\beta=\beta N$, hence to $N^{2}=C^{2}$ by Proposition 6.7. In the nonzero nilpotent three-dimensional normal form, $N^{2}=E_{13}$ and $C^{2}=uvE_{32}$ are distinct. Scalar cancellation there therefore comes from the ordered annihilation mechanism, while a commutator formula for one chosen direction retains the separate quantifier of Proposition 6.9.

###### Corollary 6.10 (A separated three-dimensional cluster).

Let $a_{0},b_{0},c_{0}$ be limiting matrix data from a common-core completion (50), with idempotent $e$. Put $f=I-e$, assume $\operatorname{rank}f=3$, and suppose $T_{\rm core}=e(a_{0}-a_{0}b_{0}a_{0})e$ is invertible in $eM_{n}(\mathbb{C})e$. Identify $f\mathbb{C}^{n}$ with $\mathbb{C}^{3}$ and suppose $N=fa_{0}f$, $C=fc_{0}f$ are nilpotent, $N+C$ is invertible, $\beta=fb_{0}f=(N+C)^{-1}$, and $\nu=N\beta C\neq 0$ is nilpotent. For analytic raw paths through $a_{0},b_{0}$, the three eigenvalues of $T_{\varepsilon}=a_{\varepsilon}-a_{\varepsilon}b_{\varepsilon}a_{\varepsilon}$ tending to zero are $O(|\varepsilon|^{2/3})$. Off-corner perturbations are allowed, and no continuous primed-inverse path is assumed.

###### Proof.

A small circle separating zero from the limiting core spectrum defines an analytic Riesz projection $E(\varepsilon)$ with $E(0)=f$. Set

$$W(\varepsilon)=E(\varepsilon)f+(I-E(\varepsilon))(I-f).$$

Then $W(0)=I$ and $E(\varepsilon)W(\varepsilon)=W(\varepsilon)f$, so $W$ is locally invertible. On $f\mathbb{C}^{n}$, the matrix $\widehat{T}_{\varepsilon}=fW(\varepsilon)^{-1}T_{\varepsilon}W(\varepsilon)f$ has exactly the selected eigenvalues and $\widehat{T}_{0}=\nu$. With $K=W^{\prime}(0)$, $X=\left.\frac{d}{d\varepsilon}a_{\varepsilon}\right|_{0}$ and $Y=\left.\frac{d}{d\varepsilon}b_{\varepsilon}\right|_{0}$,

$$\widehat{T}^{\prime}_{0}=fT^{\prime}_{0}f+[\nu,fKf],\qquad fT^{\prime}_{0}f=X_{f}-X_{f}\beta N-N\beta X_{f}-NY_{f}N,$$

where $X_{f}=fXf$, $Y_{f}=fYf$. The second formula uses commutation of the limiting input data with $f$, and does not assume that the perturbed data commute with $f$. Theorem 4.4(4) and trace cyclicity give $\operatorname{tr}(\nu\widehat{T}^{\prime}_{0})=0$. Hence the linear characteristic coefficient of the rank-one square-zero compressed block is $O(\varepsilon^{2})$. Its determinant is also $O(\varepsilon^{2})$, since every $2\times 2$ minor of $\nu$ vanishes. Its trace is $O(\varepsilon)$. The cubic rescaling in Theorem 5.1 now applies. ∎

## 7. Rates, gaps, and the additive regime

### 7.1. Eigenvalue scales and spectral gaps

The largest small-eigenvalue modulus and the punctured spectral gap can have different orders. For nonzero leading constants and exponents $r_{1},\ldots,r_{k}$, their orders are respectively $|\varepsilon|^{\min r_{j}}$ and $|\varepsilon|^{\max r_{j}}$. Here “order” means two-sided positive bounds for small nonzero parameter on a local branch. The following table records proved cases; its last two columns give the exponents of these two quantities.

| Base and path condition | Maximum | Gap |
|---|---|---|
| $m=3$, type $[2,1]$, $\kappa_{\rm raw}\neq 0$ | $2/3$ | $2/3$ |
| Canonical $m=3$, $\alpha=0$ | $2$ | $2$ |
| Canonical $m=3$, $\alpha\neq 0$ | $1$ | $5/2$ |
| $m\geq 5$, type $[m-1,1]$, $c_{1}\kappa_{\rm raw}\neq 0$ | $1/(m-2)$ | $1/2$ |
| $m=4$, type $[3,1]$, $c_{1}\kappa_{\rm raw}\neq 0$ | $1/2$ | $1/2$ |
| $m=4$, type $[2,2]$, fixed coupling, $\kappa_{4}\neq 0$ | $1/2$ | $1/2$ |
| Zero-primary multiplicity two, $\kappa_{\rm raw}\neq 0$ | $1$ | $1$ |
| The sharp exceptional path (34) | $3/2$ | $3/2$ |
| The exceptional affine path of Example 5.13 | $1$ | $3$ |

Every row assumes nilpotent base inputs. The canonical rows also assume a nilpotent base residue, possibly zero. Theorems 5.2 and 5.7 give the three-dimensional generic and canonical exponent lists $[2/3,2/3,2/3]$, $[2,2,2]$ and $[1,5/2,5/2]$. The extremal-type rows use Theorem 5.5, and the type-$[2,2]$ row uses Proposition 5.9. The zero-primary multiplicity-two and sharp $3/2$ rows concern only the cluster tending to zero in Corollary 5.4. Its exceptional $O(|\varepsilon|^{3/2})$ bound need not be attained on every path; equation (34) is the specified sharp example. The exceptional affine path in Example 5.13 has one permanent zero branch, excluded from the gap, and two nonzero branches of orders $1$ and $3$. Corollary 5.12 shows that this cubic gap is extremal over the exceptional affine class. In the subclass with no permanent zero, the maximal gap exponent is $5/2$, attained by the canonical example in Remark 5.8. In the nilpotent-preserving family (37), two roots remain zero and both the maximum and the punctured gap of the other roots have order $|\varepsilon|^{1/(m-2)}$. When the small cluster contains nonzero eigenvalues tending to zero, adjoining a fixed invertible core leaves the full gap determined by that cluster for sufficiently small nonzero parameter. For an invertible matrix $T$, spectral mapping gives

$$\rho(T^{-1})=\operatorname{gap}(T)^{-1}\leq\|T^{-1}\|.$$

This is an equality for the inverse spectral radius and a lower bound for the inverse norm. A general upper norm estimate requires information beyond the spectral gap.

###### Example 7.1 (A flat smooth gap).

The quadratic complementary law of Proposition 6.8 also gives a smooth path with an independently moving scalar core. Set $e=E_{11}$ in $M_{3}(\mathbb{C})$ and hold $b^{-1}=2e+E_{23}+E_{32}$ fixed. For real $\delta\neq 0$, put $\eta(\delta)=\exp(-1/\delta^{2})$ and set $\eta(0)=0$. The smooth inputs

$$a_{\delta}=(1+\delta)e+E_{23}+\eta(\delta)(E_{22}+E_{33}),\qquad c_{\delta}=b^{-1}-a_{\delta}$$

satisfy, for small $\delta$,

$$\|a_{\delta}-a_{0}\|=\|c_{\delta}-c_{0}\|=\max\{|\delta|,\eta(\delta)\}=|\delta|.$$

Their output is

$$t_{\delta}=\frac{1-\delta^{2}}{2}e-\eta(\delta)^{2}(E_{23}+E_{32}).$$

For sufficiently small nonzero $\delta$ it is invertible and $\operatorname{gap}(t_{\delta})=\exp(-2/\delta^{2})$. Thus the gap closes faster than every positive power of the raw input displacement. The path is smooth but not analytic at zero. Remaining finite-order rate questions require a specified dimension and analytic, algebraic, or otherwise restricted path or direction class.

In the three-dimensional exceptional affine class, Proposition 5.11 computes the exponents; Problem 8.1 concerns the remaining geometric classification.

### 7.2. Inverse selection and continuity

The following is the finite-dimensional form of Badea–Mbekhta [2, Theorem 3.2]. Their operator theorem states a supremum; the matrix argument below also proves attainment by a reflexive inverse.

###### Proposition 7.2 (A constrained spectral-gap formula).

Let $T\in M_{m}(\mathbb{C})$, $m\geq 1$, and let $X_{*}(T)$ be the sum of its primary spaces for nonzero eigenvalues. Then

$$\operatorname{gap}(T)=\max_{\begin{subarray}{c}S\in M_{m}(\mathbb{C}),\ TST=T\\ SX_{*}(T)\subseteq X_{*}(T)\end{subarray}}\frac{1}{\rho(S)},\qquad 1/0=+\infty.$$

The maximum is attained by an $S$ also satisfying $STS=S$.

###### Proof.

If $X_{*}(T)\neq\{0\}$, write $T=M\oplus J$ in primary coordinates, where $M$ is invertible and $J$ is nilpotent; the nilpotent summand may be absent. Every allowed $S$ has the form

$$S=\begin{pmatrix}M^{-1}&B\\ 0&D\end{pmatrix},\qquad BJ=0,\qquad JDJ=J.$$

Consequently $\rho(S)\geq\rho(M^{-1})=\operatorname{gap}(T)^{-1}$. In Jordan coordinates for $J$, let $L$ be the direct sum of the reverse shifts on its Jordan blocks. Then $L$ is nilpotent, $JLJ=J$ and $LJL=L$, so $M^{-1}\oplus L$ is a reflexive inverse attaining the bound. If $T$ is nilpotent, the same reverse shifts give a nilpotent reflexive inverse and attain $+\infty$. ∎

*Why output-primary invariance is needed.* The invariance condition is essential even for a residue of two nilpotent inputs. In the scalar specialization of (47), fix $T=R_{2}=\tfrac{1}{2}E_{12}+E_{22}$ and put

$$S_{\delta}=(2-2\delta)E_{21}+\delta E_{22}\qquad(\delta\in\mathbb{C}).$$

Direct multiplication gives $TS_{\delta}T=T$, $S_{\delta}TS_{\delta}=S_{\delta}$ and $S_{\delta}^{2}=\delta S_{\delta}$; also $\det(zI-S_{\delta})=z^{2}(z-\delta)$. Thus $\operatorname{gap}(T)=1$, whereas $1/\rho(S_{\delta})=1/|\delta|$ is unbounded for nonzero $\delta\to 0$. Here $X_{*}(T)=\operatorname{span}(e_{1}+2e_{2})$ and $S_{\delta}(e_{1}+2e_{2})=2e_{2}\notin X_{*}(T)$. The realizing nilpotent inputs have common core zero, whose preservation imposes no condition. It is the output’s nonzero primary space that must be preserved in the gap formula.

The raw-input splitting paths considered above need not lift continuously to the prescribed canonical inverse coordinates within the finite-Drazin Hua class, as Example 5.6 shows. In complex Banach algebras, [8, Theorem 8.3] characterizes continuity of the core and candidate along convergent raw pairs whose terms and limit are full configurations: intertwining holds and the input remainders are quasinilpotent. Its criterion uses uniform input spectral gaps. Theorem 8.4 of that paper adds an equivalent output-gap criterion on the restricted class, where the residues at every term and at the limit are also quasinilpotent. Proposition 9.6 and Remark 9.7 concern local variation of augmented outer-inverse data. The splitting results here concern small output eigenvalues along specified raw paths and assert neither continuity of the inverse coordinates nor a uniform inverse-norm bound.

*Fixed reflexive inversion and discontinuous Drazin inversion.* For the scalar family $R_{x}=\tfrac{1}{2}E_{12}+\tfrac{x}{2}E_{22}$, the identity $R_{x}^{2}=(x/2)R_{x}$ gives

$$R_{x}^{\mathrm{D}}=2x^{-2}E_{12}+2x^{-1}E_{22}\quad(x\neq 0),\qquad R_{0}^{\mathrm{D}}=0.$$

For $x\neq 0$,

$$\operatorname{gap}(R_{x})=|x|/2,\qquad\rho(R_{x}^{\mathrm{D}})=2/|x|,\qquad\|R_{x}^{\mathrm{D}}\|=\frac{2\sqrt{1+|x|^{2}}}{|x|^{2}}.$$

The fixed reflexive inverse $G=2E_{21}$ remains bounded while the Drazin inverse diverges, and its norm grows faster than its spectral radius. Both realizing inputs remain nilpotent with Drazin inverses zero, so their common core and the prescribed core candidate are constantly zero. The candidate succeeds at $x=0$ and fails for $x\neq 0$, although the actual output Drazin inverse exists for every $x$. For $x\neq 0$ the residue is not quasinilpotent, so this path leaves the restricted class required for the output-gap continuity criterion just cited.

### 7.3. The additive comparison

The requirement that the two remainders have invertible sum also identifies the relevant additive regime. For Banach generalized Drazin invertible elements $x,y$, the compatibility conditions in Castro-González and Koliha [5, equation (3.1)] are

$$x^{\pi}y=y,\qquad xy^{\pi}=x,\qquad y^{\pi}xyx^{\pi}=0,\qquad x^{\pi}=1-xx^{\mathrm{gd}},\quad y^{\pi}=1-yy^{\mathrm{gd}}.$$

For quasinilpotent inputs, $x^{\pi}=y^{\pi}=1$, and these conditions reduce to $xy=0$. For every nonzero complex $\lambda$,

$$(\lambda-x)(\lambda-y)=\lambda(\lambda-x-y).$$

The factors on the left are invertible, so $x+y$ is quasinilpotent and cannot be invertible in a nonzero Banach algebra. This is the quasinilpotent specialization used in the first case of their Theorem 3.3, through Lemma 2.4. The comparison concerns those actual conditions, not all additive generalized-Drazin results.

In our complementary corner, an arbitrary pair of quasinilpotent inputs with invertible sum can be completed by taking $a=e+N$, $c=e+C$, $a^{\prime}=c^{\prime}=e$ and $b=\tfrac{1}{2}e+(N+C)^{-1}_{f\mathcal{A}f}$ in a complex unital Banach algebra. The equations of Section 6 verify the completion. Conversely, common-core coupling makes that sum invertible in its corner. Thus input-pair completion is settled. Quasinilpotence of $\nu$ remains the separate condition for success of the prescribed core inverse. Theorem 3.1 settles the matrix residue set over every infinite field in every dimension $m\geq 2$. The coefficient construction and Banach consequences in Theorem 6.1 and Example 6.2 retain their separate scope.

## 8. Remaining questions

The infinite-field residue set, the generic extremal laws, the universal full-cancellation criterion and the finite exceptional affine coefficient test are settled here. Questions remain about the geometry of exceptional directions and of realizing pairs. The finite-field obstruction in Remark 3.2 does not provide a classification over other finite fields.

###### Problem 8.1 (Geometry of exceptional affine directions).

Fix nilpotent $N,C\in M_{3}(\mathbb{C})$ with invertible sum and nonzero nilpotent residue. For a specified complex linear space $L\subseteq M_{3}(\mathbb{C})$ with $\kappa|_{L}=0$, consider

$$A_{\varepsilon}=N+\varepsilon X,\qquad C_{\varepsilon}=C-\varepsilon X,\qquad X\in L.$$

Proposition 5.11 computes the exponents for each $X$ and the generic exponent list on $L$. Determine which valuation and exponent loci occur, their dimensions and closure relations, and how these depend on the base and on $L$. The normal form in Lemma 4.5 places $L$ in one of the two exceptional hyperplanes; the geometry of its further coefficient loci is not classified by the finite test. For general analytic paths, a corresponding question must also specify the allowed higher input coefficients.

###### Problem 8.2 (Compatible singular lifting).

The unconstrained roots of nonsingular $K=I-4bt$ are classified in [7, Section 1.6, Theorems 1.24 and 1.26]. Beyond the simple nonzero-spectrum base of Proposition A.4, determine which roots and analytic selections are compatible with a specified spectral-configuration stratum (Remark A.2) when eigenvalues of $K$ collide or reach zero. The generic monodromy on that base is settled. Singularity of the target $t$ means $1\in\sigma(K)$; singularity of the square-root target $K$ means $1/4\in\sigma(bt)$. These are different conditions.

###### Problem 8.3 (Geometry of nonnilpotent residues).

For a prescribed nonnilpotent residue, determine which further kernel/image incidences and ordered annihilation patterns are possible or forced among its nilpotent realizing pairs, beyond Lemma 2.1 and the rank-one zero-primary conclusion of Section 4. Theorem 3.1 settles which matrices occur. It does not classify all pairs realizing a fixed target.

## Appendix A Square roots of the raw Hua equation

This appendix concerns $t=a-aba$ with $b,t$ prescribed, before imposing compatibility conditions on generalized-inverse data. The root counts, critical-point criterion, and covering statement use their stated finite-dimensional hypotheses; the additional spectral-intertwining condition is discussed separately.

###### Proposition A.1 (The algebraic square-root correspondence).

Let $\mathcal{R}$ be a unital ring in which $2$ is invertible, let $b\in\mathcal{R}^{\times}$, and prescribe $t\in\mathcal{R}$. The raw equation $t=a-aba$ is equivalent, through

$$y=ba,\qquad X=1-2y,$$

to $X^{2}=1-4bt$. Its inverse parametrization is $a=\tfrac{1}{2}b^{-1}(1-X)$. The exchange $a\leftrightarrow c=b^{-1}-a$ is $X\leftrightarrow-X$. Every solution $y$ commutes with $bt$.

For $M_{n}(\mathbb{C})$, if $bt$ has $n$ distinct eigenvalues, none equal to $1/4$, there are exactly $2^{n}$ raw solutions. At $t=0$ the raw solutions are $b^{-1}$ times the idempotents, so the fiber is infinite for $n\geq 2$. These counts do not impose intertwining or spectral-configuration hypotheses.

###### Proof.

Multiplication on the left by $b$ gives $bt=y-y^{2}$. Completing the square proves the equivalence and its inverse. The exchange replaces $y$ by $1-y$. Commutation follows because $bt$ is a polynomial in $y$. In the stated matrix case, a square root commutes with $K=I-4bt$. This matrix has distinct nonzero eigenvalues, so its commutant is diagonal in an eigenbasis and each eigenline has two square-root choices. At $t=0$ the equation is $y^{2}=y$. For $n\geq 2$, the idempotents $E_{11}+sE_{12}$, $s\in\mathbb{C}$, already give infinitely many distinct solutions after left multiplication by $b^{-1}$. ∎

###### Remark A.2 (Raw solutions and spectral configurations).

The finite count and the possible infinite matrix-root fibers are standard phenomena; see Higham [7, Sections 1.4 and 1.6, Theorems 1.24 and 1.26] for roots of nonsingular matrices. For the present matrix comparison, the spectral-intertwining condition is $pb=br$ with $p=aa^{\mathrm{D}}$ and $r=cc^{\mathrm{D}}$. If $t$ is invertible in the matrix case, $t=abc$ forces $a,c$ invertible by determinants, so every raw solution is classical. Without this extra condition, even the finite raw count need not count spectral configurations. For $b=I_{2}$ and $t=\operatorname{diag}(0,-2)$ there are four raw solutions. Indeed $K=I-4bt=\operatorname{diag}(1,9)$, so all roots and raw solutions are diagonal in these coordinates. The first coordinate of $a$ is $0$ or $1$, and that of $c$ is its complement, so their Drazin core projections differ in that coordinate. None satisfies the spectral intertwining condition for $b=I_{2}$.

On the simple nonzero-spectrum base of Proposition A.4, this gives a general dichotomy. If $t$ is invertible, every raw solution is classical, as above. If $t$ is singular, $K=I-4bt$ has eigenvalue $1$ on exactly one eigenline. Since $X^{2}=K$ implies $XK=KX$, each root is diagonal in an eigenbasis of $K$: it chooses $+1$ or $-1$ on that line and has no other eigenvalue $\pm 1$. Hence precisely one of $a=\tfrac{1}{2}b^{-1}(I-X)$ and $c=\tfrac{1}{2}b^{-1}(I+X)$ is singular, and the other is invertible. The invertible input has canonical Drazin core $I$. If $p=I$, the relation $pb=br$ and invertibility of $b$ force $r=I$; if $r=I$, they force $p=I$. Either conclusion contradicts singularity of the other input. Thus no raw solution here satisfies spectral intertwining. No commutation of $b$ with $X$ is used. This dichotomy is confined to the specified simple-spectrum base.

###### Proposition A.3 (Critical points and analytic selection).

For fixed $b\in GL_{n}(\mathbb{C})$, the derivative of $a\mapsto a-aba$ is invertible at $a$ if and only if

$$\sigma(X)\cap(-\sigma(X))=\varnothing,\qquad X=I-2ba.$$

Thus singularity of $a-c$ is not the entire critical locus. Pointwise solvability of the raw equation along a path does not imply a holomorphic choice of inputs.

###### Proof.

For a direction $H$ put $Z=bH$. Left multiplication by $b$ transforms the derivative into

$$Z-Zy-yZ=\tfrac{1}{2}(XZ+ZX),\qquad y=ba.$$

The operator $L_{X}:Z\mapsto XZ+ZX$ has matrix $I\otimes X+X^{T}\otimes I$ under column vectorization. Triangularizing the two tensor factors shows that its eigenvalues are the sums $\lambda_{i}(X)+\lambda_{j}(X)$, counted with multiplicity. This proves the criterion, the finite-dimensional Sylvester separation condition; see [3, Section 2]. When the derivative is invertible, the complex analytic inverse-function theorem applied to the polynomial map $a\mapsto a-aba$ supplies a local analytic inverse near that point. This local existence argument is separate from the failure of analytic selection at the critical point below.

For a concrete critical point, take $b=I_{2}$ and $a_{s}=\bigl(\begin{smallmatrix}2&s\\ 0&-1\end{smallmatrix}\bigr)$. Then $a_{s}-a_{s}^{2}=-2I_{2}$ for every $s$, while $a_{s}-c_{s}=\bigl(\begin{smallmatrix}3&2s\\ 0&-3\end{smallmatrix}\bigr)$ is invertible. The corresponding $X$ has eigenvalues $-3,3$, so $L_{X}$ is singular. This is an infinite classical fiber. For analytic selection take scalars $b=1$ and $t(z)=(1-z)/4$. The square-root equation is $X(z)^{2}=z$. Pointwise solutions exist, but a holomorphic solution at zero would have a square with even vanishing order, a contradiction. Here $t(z)\neq 0$ locally, so even pointwise classical solvability does not repair the lifting problem. ∎

###### Proposition A.4 (The generic square-root cover).

On the open set of raw base pairs $(b,t)$ for which $b$ is invertible and $K=I-4bt$ has distinct nonzero eigenvalues, the raw solution map is a $2^{n}$-sheeted unbranched cover. Its monodromy on the set of sign choices is the signed-permutation action of $(\mathbb{Z}/2\mathbb{Z})^{n}\rtimes S_{n}$. This is a statement on that specified open set, not a global fibration or a critical-locus description.

###### Proof.

The change of variables $(b,t)\leftrightarrow(b,K)$ identifies the base with $GL_{n}(\mathbb{C})$ times the simple nonzero-spectrum locus. Locally the simple eigenvalues $\mu_{i}$ are analytic by the implicit-function theorem for the characteristic polynomial. Their spectral projections are the analytic matrices

$$E_{i}=\prod_{j\neq i}\frac{K-\mu_{j}I}{\mu_{i}-\mu_{j}}.$$

Choosing local square-root branches for the nonzero $\mu_{i}$, every square root has the form

$$X=\sum_{i=1}^{n}\epsilon_{i}\sqrt{\mu_{i}}\,E_{i},\qquad\epsilon_{i}\in\{1,-1\}.$$

The $2^{n}$ expressions are distinct local analytic branches. Continuation around any loop permutes the eigenlines and may change their square-root signs, so the monodromy is contained in the signed-permutation group. A diagonal loop moving one eigenvalue once around zero while avoiding the other fixed eigenvalues changes that sign alone; take $b$ fixed and recover $t$ from $K$. Paths interchanging two eigenvalues while avoiding zero, combined with a path of basis changes ending at the corresponding permutation matrix, give loops whose eigenline permutations are transpositions. Their possible additional sign changes can be canceled by the first loops. These operations generate the full signed-permutation action. ∎

## Acknowledgments

The author would like to acknowledge the sincere support provided by the library facilities of the Harish-Chandra Research Institute (HRI), Prayagraj (Allahabad), India, during the author’s five-year visiting period at the institute. This was the time when principal ideas pertaining to this program were conceived. This support was greatly facilitated by the then Director, Prof. Pinaki Majumdar, to whom the author is infinitely grateful. The author is also thankful to Prof. Ilya Spitkovsky for his academic support.
