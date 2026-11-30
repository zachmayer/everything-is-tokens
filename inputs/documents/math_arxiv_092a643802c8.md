---
url: https://arxiv.org/abs/2611.23031v1
published: 2026-11-17T16:33:27+00:00
source: arxiv
domain: math
license: CC0-1.0
---

# Invariant flags and integral matrices with prescribed characteristic polynomial

We give an asymptotic formula for integral matrices with a prescribed characteristic polynomial in an expanding entry box over a number field. For cyclic matrices, normalized logarithmic covolumes of a primary invariant flag become uniform on a permutohedral chamber. Their joint distribution with the rescaled matrix factors for tests invariant under reflections at the real places. Separating irreducible factors of multiplicities $e_{i}$ into distinct translates multiplies the leading coefficient by $\prod_{i}e_{i}!$. We also bound every noncyclic rational type.

## 1. Introduction

How many integral $n\times n$ matrices in a large box are nilpotent? Compare this count with the count in the same box of matrices whose eigenvalues are $0,1,\ldots,n-1$. We shall see that the ratio tends to $1/n!$. A regular nilpotent matrix has a unique full invariant flag. A matrix with the indicated distinct eigenvalues has one such flag for each ordering of its eigenlines. To pass from this observation to a count of integral matrices one must also determine how the lattices in those flags are distributed.

### 1.1. The counting problem

Let $K$ be a number field with ring of integers $\mathcal{O}=\mathcal{O}_{K}$. Write $S_{\infty}=\{v:v\mid\infty\}$, $K_{\infty}=\prod_{v}K_{v}$ (over $S_{\infty}$), $q_{v}=[K_{v}:\mathbb{R}]$, $q=[K:\mathbb{Q}]=\sum_{v}q_{v}$, and $D_{m}=\binom{m}{2}$, $D=D_{n}$.

For $X=(X_{v})_{v}\in M_{n}(K_{\infty})$, use ordinary real or complex modulus and put

$$H_{\Box}(X)=\max_{v,a,b}|(X_{v})_{ab}|,\qquad H_{\mathrm{F}}(X)=\max_{v}\|X_{v}\|_{\mathrm{F}},\qquad\|X_{v}\|_{\mathrm{F}}^{2}=\sum_{a,b}|(X_{v})_{ab}|^{2}.$$

We identify $M_{n}(K)$ with its diagonal image. For monic $f\in\mathcal{O}[t]$ of degree $n\geq 1$, let

$$\mathcal{X}_{f}(\mathcal{O})=\{X\in M_{n}(\mathcal{O}):\chi_{X}=f\},\qquad\mathcal{X}_{f}^{\rm cyc}(\mathcal{O})=\{X\in\mathcal{X}_{f}(\mathcal{O}):\min_{X}=f\},$$

where $\chi_{X}=\det(tI_{n}-X)$ and $\min_{X}$ is the minimal polynomial over $K$. The counting function for $T\geq 0$ is

$$N_{f}^{\Box}(T)=\#\{X\in\mathcal{X}_{f}(\mathcal{O}):H_{\Box}(X)\leq T\}.$$

Factor $f=\prod_{i=1}^{k}p_{i}^{e_{i}}$ over $K$, with distinct monic irreducibles $p_{i}$, and put

$$d_{i}=\deg p_{i},\qquad n=\sum_{i}d_{i}e_{i},\qquad\ell=\sum_{i}e_{i},\qquad S(T)=T^{qD}(\log T)^{\ell-1}\quad(T>1).$$

We call $g$ a *separation of $f$* if it is a product

$$g(t)=\prod_{i=1}^{k}\prod_{j=1}^{e_{i}}p_{i}(t-a_{ij}),\qquad a_{ij}\in\mathbb{Z},$$

whose displayed factors are pairwise distinct. The shifts are fixed as $T\to\infty$. Such shifts exist: the coefficient of $t^{d_{i}-1}$ in $p_{i}(t-a)$ is its original coefficient minus $d_{i}a$. Each previously chosen factor therefore excludes at most one integer $a$. The $p_{i}$ belong to $\mathcal{O}[t]$ since $\mathcal{O}$ is integrally closed. Our first count can be read directly in terms of $f$ and $g$. Theorem 1.2 gives

$$N_{f}^{\Box}(T)\sim\frac{N_{g}^{\Box}(T)}{\prod_{i=1}^{k}e_{i}!}.$$

To see where the factorials enter, we now describe a statistic of a cyclic matrix whose distribution distinguishes the two fibers.

### 1.2. The invariant flag and its limiting chamber

Choose an ordering $i(1),\ldots,i(\ell)$ in which the $e_{i}$ copies of each primary factor occur consecutively. After $j$ factors the cumulative polynomial and its degree are

$$g_{j}=\prod_{a=1}^{j}p_{i(a)},\qquad b_{j}=d_{i(j)},\qquad r_{j}=\deg g_{j}=\sum_{a=1}^{j}b_{a},\qquad g_{0}=1,\quad r_{0}=0.$$

For a cyclic $X$, the kernels $F_{j}=\ker_{K}g_{j}(X)$ form a flag with $\dim_{K}F_{j}=r_{j}$. Write $L_{j}=F_{j}\cap\mathcal{O}^{n}$ (so $L_{0}=0$) and $H_{j}=\covol(L_{j})$ in the Euclidean subspace metric of Minkowski space, with $H_{0}=1$. The successive covolumes are $H_{j}/H_{j-1}$ in the quotient metric. For $Q(r)=qr(n-r)/2$ and $T>1$, put

$$x_{T,j}=\frac{\log(H_{j}/H_{j-1})-\ell^{-1}\log H_{\ell}}{\log T}-Q(r_{j})+Q(r_{j-1}).$$

The logarithms and the $Q$-terms telescope, so $x_{T}$ belongs to the hyperplane $\mathcal{H}=\{x\in\mathbb{R}^{\ell}:\sum_{j}x_{j}=0\}$. For $I\subseteq\{1,\ldots,\ell\}$ write $b(I)=\sum_{j\in I}b_{j}$ and $x(I)=\sum_{j\in I}x_{j}$. Define

$$\displaystyle Z \displaystyle=\{x\in\mathcal{H}:x(I)\geq-Q(b(I))\text{ for all }I\},$$

$$\displaystyle P \displaystyle=\{x\in Z:x_{j}\leq x_{j+1}\text{ if }i(j)=i(j+1)\}.$$

Integrate on $\mathcal{H}$ against $dx=dx_{1}\cdots dx_{\ell-1}$, assigning mass one to the point when $\ell=1$. The polytope $Z$ is the centered squarefree polytope of Cai and Deng [3, Lemma 6.1 and Proposition 5.8] for the separated degrees. Integral image indices will account for the additional inequalities defining $P$.

### 1.3. The joint distribution and the counting constant

Let $\mathcal{K}_{v}=O(n)$ for $K_{v}=\mathbb{R}$ and $\mathcal{K}_{v}=U(n)$ for $K_{v}=\mathbb{C}$. Set $\mathfrak{n}_{n}(K_{v})=\{U:U_{ab}=0\text{ for }a\geq b\}$ and

$$\eta_{n,v}(B)=\int_{\mathcal{K}_{v}}\int_{\mathfrak{n}_{n}(K_{v})}B(kUk^{-1})\,dU\,dk,\qquad\eta_{n}=\bigotimes_{v}\eta_{n,v}.$$

Here $dk$ is probability Haar measure, and $dU$ is entry Lebesgue measure, $dx\,dy$ per complex entry. Write $r_{1}=\#\{v:K_{v}=\mathbb{R}\}$ and ${\rm sgn}:\mathcal{O}^{\times}\to\{\pm 1\}^{r_{1}}$ for the vector of real signs. At a real place let $R_{v}$ act as $\operatorname{diag}(-1,1,\ldots,1)$ there and as the identity elsewhere. Write $\kappa_{m}=\pi^{m/2}/\Gamma(1+m/2)$ for the Euclidean unit ball volume. Unitary or orthogonal invariance of the Frobenius norm gives $\eta_{n,v}(\mathbf{1}_{\|\cdot\|_{\mathrm{F}}\leq 1})=\kappa_{q_{v}D}$. For a separation $g$, write $C^{\mathrm{F}}_{K,g}$ for the squarefree leading coefficient with height $H_{\mathrm{F}}$ in [3, Theorem 1.2] and put

$$a_{K,g}=C^{\mathrm{F}}_{K,g}\Big/\Big(\vol(Z)\prod_{v\mid\infty}\kappa_{q_{v}D}\Big).$$

###### Theorem 1.1 (Joint distribution at the free lattice).

For fixed $K,f$, a primary ordering and a separation $g$, let $\psi:\mathcal{H}\to\mathbb{R}$ be bounded continuous and let $B\in C_{c}(M_{n}(K_{\infty}))$. If $n$ is even and ${\rm sgn}(\mathcal{O}^{\times})\neq\{\pm 1\}^{r_{1}}$, assume also

$$B(R_{v}YR_{v}^{-1})=B(Y)\qquad(v\ \text{real},\ Y\in M_{n}(K_{\infty})).$$

Then

$$\lim_{T\to\infty}\frac{1}{S(T)}\sum_{\begin{subarray}{c}X\in M_{n}(\mathcal{O})\\ \min_{X}=\chi_{X}=f\end{subarray}}\psi(x_{T}(X))B(X/T)=a_{K,g}\int_{P}\psi(x)\,dx\;\eta_{n}(B).$$

In particular this allows arbitrary continuous compactly supported angular tests over $\mathbb{Q}$ and over totally imaginary fields. The sign restriction can be essential, as the quadratic example following Lemma 4.5 shows. For $t^{2}+1$ over $\mathbb{Q}(\sqrt{3})$, the example following Proposition 4.7 computes the mixed-sign proportion $3/10$. For a cyclic matrix chosen uniformly in the entry box, $x_{T}$ tends in distribution to uniform measure on $P$. The product in (1.3) expresses its asymptotic independence of the scaled matrix for those tests. Its flag *directions* are a different statistic: at a regular nilpotent limit $Y_{v}$, the limiting $r_{j}$-plane is $\ker Y_{v}^{r_{j}}$.

For the entry box we need the local factor $J_{n,v}=\eta_{n,v}(\mathbf{1}_{\|\cdot\|_{\max}\leq 1})$.

###### Theorem 1.2 (Counting and separation).

For fixed $K,f$ and every separation $g$ in (1.2),

$$N_{f}^{\Box}(T)\sim C_{K,f}^{\Box}T^{qD}(\log T)^{\ell-1},\qquad C_{K,f}^{\Box}=\frac{C^{\mathrm{F}}_{K,g}}{\prod_{i}e_{i}!}\prod_{v\mid\infty}\frac{J_{n,v}}{\kappa_{q_{v}D}}.$$

For the single global Euclidean ball the corresponding coefficient is given in Section 6. For the same entry box on both fibers,

$$\lim_{T\to\infty}N_{f}^{\Box}(T)/N_{g}^{\Box}(T)=1/\prod_{i}e_{i}!.$$

For $n=1$ the count is eventually one, and the zero-dimensional ball has mass one. In particular, if $g_{1},g_{2}$ are two separations of the same $f$, then $C^{\mathrm{F}}_{K,g_{1}}=C^{\mathrm{F}}_{K,g_{2}}$. The proof obtains the common density and the ratio (1.5) before using the squarefree counting theorem to evaluate the absolute coefficient.

### 1.4. Smaller orbits and examples

###### Example.

Take $K=\mathbb{Q}$ and $f=t^{2}$. A nonzero matrix has a unique eigenline, with primitive generator $v$ up to sign. Then

$$H_{1}=\|v\|_{2},\qquad x_{T,1}=\frac{\log\|v\|_{2}}{\log T}-\frac{1}{2},\qquad x_{T,2}=-x_{T,1}.$$

The full interval for $x_{1}$ is $[-1/2,1/2]$. The chamber $x_{1}\leq x_{2}$ cuts this to $[-1/2,0]$, and Theorem 1.1 gives the uniform law there. At finite height the endpoint can be exceeded. Take $m\geq 2$, $v=(m,m-1)^{t}$, $X=v(1-m,m)$, $T=m^{2}$. Then $X^{2}=0$, $H_{\Box}(X)=T$, and

$$x_{T,1}=\frac{\log(1+(1-1/m)^{2})}{2\log T}>0.$$

This gives deviations of order $1/\log T$ even on regular compact support. Section 7 computes the limiting distribution directly.

###### Corollary 1.3 (The noncyclic contribution).

Suppose some $e_{i}\geq 2$ and put $\delta=\min_{e_{i}\geq 2}d_{i}$. The matrices in (1.1) whose minimal polynomial is a proper divisor of $f$ contribute

$$O_{K,f}\!\left(T^{q(D_{n}-\delta)}(\log(2T))^{\ell-2}\right).$$

###### Corollary 1.4 (The rational coefficient).

For $K=\mathbb{Q}$, put $L_{1}=1$, $L_{m}=\prod_{h=2}^{m}\pi^{-h/2}\Gamma(h/2)\zeta(h)$, and let $A_{p}$ be the residue at $s=1$ of the ideal zeta function of $\mathbb{Z}[t]/p$. Then the leading coefficient in (1.4) is

$$\frac{J_{n,\mathbb{R}}}{L_{n}}\,n^{\ell-2}\prod_{i=1}^{k}\frac{(d_{i}A_{p_{i}})^{e_{i}}}{e_{i}!}.$$

More generally, let $r_{ij}$ be the number of primary Jordan chains for $p_{i}$ of length at least $j$. The exponent in the upper bound for this rational type is

$$\frac{q}{2}\bigl(n^{2}-\textstyle\sum_{i,j}d_{i}r_{ij}^{2}\bigr).$$

The expression in parentheses is the algebraic dimension of its conjugacy orbit. Lemma 5.2 computes this dimension. Proposition 5.3 supplies the logarithmic factor as well.

For $f=(t^{2}+1)^{2}$ over $\mathbb{Q}$, the residue of the ideal zeta function of $\mathbb{Z}[i]$ is $\pi/4$ and $L_{4}=\pi^{2}\zeta(3)/1080$. Corollary 1.4 gives

$$N_{f}^{\Box}(T)\sim\frac{135J_{4,\mathbb{R}}}{\zeta(3)}\,T^{6}\log T.$$

Here the noncyclic type satisfies $X^{2}+I=0$ and contributes $O(T^{4})$. Over $\mathbb{Q}(i)$ the same polynomial has two primary factors, each of multiplicity two. The scale becomes $T^{12}(\log T)^{3}$, and the chamber occupies one quarter of that for a separation. Over $\mathbb{Q}$ it occupies one half. In the split rational cubic case the coefficients for a triple root, a double and a simple root, and three different roots are respectively $6,18,36$ in units of $J_{3,\mathbb{R}}/\zeta(3)$.

### 1.5. Earlier results and strategy of proof

Eskin, Mozes and Shah [5] related the integral count for an irreducible polynomial over $\mathbb{Q}$ to its real orbital volume; Shah [19] evaluated the arithmetic normalization. For distinct rational roots the logarithm already occurs in the work of Shapira and Zheng [20]. Zhang [23, Theorem 1.5] obtained the squarefree counting asymptotic in a single global Euclidean ball over number fields from translates of maximal tori. His work on observable subgroups [25] treats translated homogeneous measures more generally.

On a repeated primary fiber, even a single rational conjugacy class can contain infinitely many integral classes: the matrices $mE_{12}$, $m\geq 1$, are separated by their entry ideals. The summation over these classes is part of the fixed-lattice problem.

Cai and Deng [3, Theorems 1.1 and 1.2] compute the squarefree constant in terms of zeta functions of orders; Jeon and Lee [10] give related orbital integral formulas. We use the normalization of [3] for $g$, for which the rational centralizer is a torus. In the cyclic $f$-fiber the centralizer is the unit group of $K[t]/(f)$; its unipotent radical has dimension $\sum_{i}d_{i}(e_{i}-1)$. Integral conjugacy for such regular matrices is studied by Hertling and Larabi [9].

Ostafe and Shparlinski [15] bound the number of integer matrices with prescribed discriminant. At discriminant zero their count ranges over characteristic polynomials with a repeated root. Here each polynomial, including its multiplicities, is fixed. For $f$ varying with $T$, Browning, Gundlach and Sawin [2] bound the integer count uniformly in its coefficients. Habegger [7] proves an absolute $O(T^{3}(\log T)^{6})$ bound in degree three. Sarkar [17] obtains an effective asymptotic in the totally real irreducible cubic case. The constants and limiting operations here concern a fixed fiber.

For distinct eigenvalues $\lambda,\mu$, writing $s=\lambda+\mu$ gives the affine quadric $(2a-s)^{2}+4bc=(\lambda-\mu)^{2}$, with $2a-s\equiv-s\bmod 2\mathcal{O}$. Comparisons with Xu–Zhang [21], Kelmer–Kontorovich [11] and Zhang [24] must therefore retain the congruence and the archimedean region. The double-root fiber is the level-zero cone. Section 7 treats smooth and double-root fibers by counting eigenlines in the same sharp box.

Here is how the two counting assertions fit together. Each cyclic matrix determines a flag once the primary order is prescribed. Swapping two distinct factors gives two complementary kernels in the same two-layer quotient. Their volume angle is controlled by the resultant. Equal factors instead supply an integral image index and order two consecutive logarithmic heights. These inequalities select $P$ from $Z$. Their volume ratio counts integral matrices only if the density above the two chambers agrees.

Section 3 computes that density on the space of lattices. Shears fill every rectangular entry except an intertwiner between consecutive equal factors. Its norm tends to infinity in the chamber interior. Averaging its unit orbit supplies ordinary entry measure, uniformly in the remaining shapes. Section 4 bounds the mass of lattices with a nonzero vector near a limiting kernel. This excludes the proper homogeneous measures compatible with the unipotent action and permits localization at $\mathcal{O}^{n}$. Keeping the prefix-height weight through this argument gives (1.3). The singular types are estimated separately in Section 5; Section 6 then identifies the coefficient. Two appendices evaluate the archimedean factors and give an identity at finite height.

## 2. Covolumes of invariant subspaces

Assume $n\geq 2$ throughout the geometric argument. The two flag identities used in Section 1.2 follow directly from cyclicity and the quotient metric:

$$K^{n}\simeq K[t]/(f),\qquad F_{j}\simeq(f/g_{j})/(f),\qquad\dim_{K}F_{j}=r_{j},\qquad H_{j}=H_{j-1}\covol(L_{j}/L_{j-1}).$$

The last identity uses the orthogonal projection of $L_{j}$ to $F_{j}/F_{j-1}$.

Write $L_{\rm std}=\mathcal{O}^{n}$ in its Minkowski embedding and put

$$G=\{h\in\GL_{n}(K_{\infty}):\prod_{v}|\det h_{v}|^{q_{v}}=1\},\quad\Gamma=\GL_{n}(\mathcal{O}),\quad\mathcal{X}=G/\Gamma,\quad L=hL_{\rm std}.$$

Give $\mathcal{X}$ its invariant probability $\mu$. The rational space of $L$ is $V_{L}=L\otimes_{\mathcal{O}}K=hK^{n}$ and its ring of integral endomorphisms is $hM_{n}(\mathcal{O})h^{-1}$. For a cyclic $X$ on $V_{L}$ with polynomial $f$, let $A=K[t]/(f)$, acting by $t\mapsto X$. A cyclic vector identifies $A\simeq V_{L}$. For an ideal $F\lhd A$ use its image under this identification and define

$$F_{\infty}=F\otimes_{\mathbb{Q}}\mathbb{R},\qquad h_{F}(L,X)=\covol_{F_{\infty}}(L\cap F_{\infty}).$$

Two cyclic identifications differ by multiplication by an element of $A^{\times}$, which preserves every ideal. Explicitly the ideals are $(d)/(f)$ for the monic divisors $d\mid f$. Thus $h_{F}$ is intrinsic to the transported invariant subspace.

### 2.1. How a change of flag changes covolumes

Let $\mathcal{N}=\{Y:Y_{v}^{n}=0\ \forall v\}$ and $\mathcal{N}^{\rm reg}=\{Y\in\mathcal{N}:Y_{v}^{\,n-1}\neq 0\ \forall v\}$. A compact matrix set $\mathcal{C}$ is *regular* if

$$\mathcal{C}\cap\mathcal{N}\ \subseteq\ \mathcal{N}^{\rm reg}.$$

A test has *regular compact support* if its support is such a set. Every bounded sequence $X/T$ from the fixed fiber has only nilpotent limit points as $T\to\infty$, since $\chi_{X/T}(t)=T^{-n}f(Tt)\to t^{n}$ at every place. We abbreviate $x_{T,j}$ to $x_{j}$.

###### Lemma 2.1 (Covolumes and image indices).

Let $X$ be cyclic, $L$ an $X$-stable lattice as above, and $X/T$ in a fixed regular compact set. An invariant ideal $F$ selects an initial segment from each primary chain. If their union of layer indices is $I$, then

$$\log h_{F}/\log T=Q(b(I))+\sum_{j\in I}x_{j}+O(1/\log T).$$

If layers $j,j+1$ belong to the same primary, let $I_{j}$ be the index of the image of $p_{i(j)}(X)$ from the upper quotient lattice in the lower quotient lattice. Then

$$\log I_{j}=(x_{j+1}-x_{j})\log T+O(1).$$

The implied constants depend on the compact set and on $K,f$.

###### Proof.

*Interchanging two distinct factors.*  Interchange adjacent layers of distinct polynomials $p,\tilde{p}$ of degrees $a,b$. Let $M$ be the saturated two-layer subquotient and $M_{p},M_{\tilde{p}}$ its intersections with the two kernels. An integral Bézout identity gives

$$up+v\tilde{p}=R,\qquad R=\operatorname{Res}(p,\tilde{p})\neq 0,\qquad RM\subseteq M_{p}+M_{\tilde{p}}\subseteq M.$$

Consequently the integral gluing index is uniformly bounded:

$$d_{M}=[M:M_{p}+M_{\tilde{p}}]\leq[M:RM]=|N_{K/\mathbb{Q}}R|^{a+b}.$$

At a limit $X_{v}/T\to Y_{v}$ on this compact set, every consecutive two-layer quotient converges along a subsequence to a regular nilpotent block. Indeed, its endpoints converge to the unique Jordan planes of their respective dimensions. A cyclic vector for the limiting quotient supplies a Krylov basis with uniformly bounded condition number on a neighborhood. Finitely many such neighborhoods suffice.

In the resulting polynomial basis put $p_{T}(t)=T^{-a}p(Tt)$ and $\widetilde{p}_{T}(t)=T^{-b}\widetilde{p}(Tt)$, with coefficients at $v$. The two kernel bases are $t^{i}\widetilde{p}_{T}$ for $0\leq i<a$ and $t^{j}p_{T}$ for $0\leq j<b$. Their separate wedges tend to wedges of distinct monomials. The combined determinant is the Sylvester determinant up to sign. Thus their real volume angle $\sigma_{v}$ satisfies

$$\sigma_{v}\asymp|\operatorname{Res}(p_{T},\widetilde{p}_{T})|_{v}^{q_{v}}=T^{-q_{v}ab}|\operatorname{Res}(p,\widetilde{p})|_{v}^{q_{v}},\qquad\prod_{v\mid\infty}\sigma_{v}\asymp T^{-qab}.$$

Here $|\cdot|_{v}$ denotes ordinary real or complex modulus. The comparison constants are uniform on the chosen compact set.

Write $H,H^{\prime}$ for the two intermediate covolumes and $H_{-},H_{+}$ for the endpoint covolumes. If $\sigma$ is the product of the real volume angles and $d_{M}=[M:M_{p}+M_{\tilde{p}}]$, the subspace and quotient volume identities give

$$\frac{HH^{\prime}}{H_{-}H_{+}}=\frac{d_{M}}{\sigma}\asymp T^{qab},\qquad Q(r+a)+Q(r+b)-Q(r)-Q(r+a+b)=qab,$$

where $r$ is the preceding dimension. Let $x^{\prime}$ denote the coordinates after the interchange, whose first position is $j$. The preceding identities give

$$(x^{\prime}_{j+1}-x_{j})\log T=\log\frac{H_{+}H_{-}}{HH^{\prime}}+qab\log T=O(1).$$

The sum of the two coordinates is unchanged, so $x^{\prime}_{j}=x_{j+1}+O(1/\log T)$ as well. Move the selected layers to the front using at most $\binom{\ell}{2}$ interchanges. The sum of their coordinates then telescopes to $\log h_{F}/\log T-Q(b(I))+O(1/\log T)$, proving (2.1).

*Two copies of one factor.*  Write $d=b_{j}=b_{j+1}$, $c_{a}=H_{a}/H_{a-1}$, and let $\overline{p}_{j}$ be the map from the upper layer to the lower layer induced by $p_{i(j)}(X)$. In any convergent sequence of adapted orthonormal frames on a regular compact set, the scaled two-layer operator tends along a subsequence to a regular nilpotent $J_{2d}$. Writing $p(t)=t^{d}+\sum_{h<d}p_{h}t^{h}$, we have at each place

$$T^{-d}p(X)=(X/T)^{d}+\sum_{h<d}p_{h}T^{h-d}(X/T)^{h}\longrightarrow J_{2d}^{d},\quad J_{2d}^{d}:K_{v}^{2d}/\ker J_{2d}^{d}\xrightarrow{\sim}\ker J_{2d}^{d}.$$

Thus each local determinant on the two $d$-dimensional layers has size $\asymp T^{d^{2}}$ in ordinary modulus; multiplying its real Jacobians gives

$$|\det_{\mathbb{R}}\overline{p}_{j}|\asymp T^{qd^{2}},\qquad I_{j}=[L_{j}/L_{j-1}:\overline{p}_{j}(L_{j+1}/L_{j})]=|\det_{\mathbb{R}}\overline{p}_{j}|\,\frac{c_{j+1}}{c_{j}},$$

where $L_{j}=L\cap(F_{j})_{\infty}$. Since $Q(r+d)-2Q(r)+Q(r-d)=-qd^{2}$,

$$(x_{j+1}-x_{j})\log T=\log(c_{j+1}/c_{j})+qd^{2}\log T=\log I_{j}+O(1).$$

∎

###### Corollary 2.2 (The chamber of admissible heights).

Fix $c>0$, a regular compact set $\mathcal{C}$, and a compact $\Omega_{0}\subset\operatorname{relint}P$. For $Y=X/T\in\mathcal{C}$ and all large $T$ one has

$$\displaystyle h_{F}\geq c\quad(0<F<A) \displaystyle\Longrightarrow\ \operatorname{dist}(x_{T},P)\leq C/\log T,$$

$$\displaystyle x_{T}\in\Omega_{0} \displaystyle\Longrightarrow\ h_{F}\geq T^{\gamma}\quad(0<F<A)$$

for $C=C(K,f,c,\mathcal{C})>0$ and some $\gamma>0$ depending also on $\Omega_{0}$. For a separation the chamber is $Z$, and

$$\vol(P)=\vol(Z)/\prod_{i}e_{i}!.$$

###### Proof.

Fix integers $0\leq m_{i}\leq e_{i}$. Let $\mathcal{A}(\boldsymbol{m})$ be the subsets selecting $m_{i}$ indices from run $i$, and let $I_{0}$ select the first $m_{i}$ there. By (2.2), $I_{j}\geq 1$ gives $x_{j}\leq x_{j+1}+O(1/\log T)$ inside a run. Consecutive exchanges therefore give

$$b(I)=b(I_{0}),\qquad x(I)\geq x(I_{0})-O(1/\log T)\quad(I\in\mathcal{A}(\boldsymbol{m})).$$

The ideal for $I_{0}$ satisfies (2.1). Its lower height bound gives $x(I_{0})+Q(b(I_{0}))\geq-O(1/\log T)$, which now holds for all $I$ in the family. The fixed finite system of chamber inequalities gives the asserted distance bound by the linear error bound for a polyhedron (or by triangulating its normal cones). Conversely, on a compact set in the interior, $x(I)+Q(b(I))$ has a positive minimum over all nonempty proper $I$. Taking $\gamma$ below that minimum and using (2.1) gives $h_{F}\geq T^{\gamma}$. When $\ell=1$ there are no proper ideals.

With $\mathfrak{S}=\prod_{i}S_{e_{i}}$ acting on the coordinates of $Z$, let $P^{\circ}=\operatorname{relint}P$. A small perturbation of $0$ strictly orders the equal-primary coordinates and keeps every proper subset inequality strict. For $\ell>1$ this proves full relative dimension, and

$$Z=\bigcup_{\sigma\in\mathfrak{S}}\sigma P,\qquad\sigma P^{\circ}\cap\tau P^{\circ}=\varnothing\quad(\sigma\neq\tau),\qquad\vol Z=|\mathfrak{S}|\vol P.$$

All these permutations preserve $dx$, and the boundaries have zero $dx$-measure. For $\ell=1$ the identity holds with the point-mass convention. ∎

### 2.2. Unfolding the flag

For a flag of $K$-subspaces $F_{\bullet}$, put $L_{j}=L\cap(F_{j})_{\infty}$ and $P_{j}=L_{j}/L_{j-1}$.

###### Lemma 2.3 (Integral flags and their measure).

Fix positive layer dimensions $b_{1},\ldots,b_{\ell}$ with sum $n$. The $\Gamma$-orbits of flags on $L_{\rm std}$ are parametrized by the ordered tuples of projective $\mathcal{O}$-modules satisfying

$$\operatorname{rank}_{\mathcal{O}}P_{j}=b_{j},\qquad\bigoplus_{j}P_{j}\simeq\mathcal{O}^{n}.$$

There are finitely many such tuples. For each tuple the unfolded flag measure, in coordinates $k\operatorname{diag}(a_{j}S_{j})u$, has height factor

$$c_{P_{\bullet}}\prod_{j<l}(a_{j}/a_{l})^{qb_{j}b_{l}}\prod_{j<\ell}d\log H_{j}.$$

Here $a_{j}>0$, $\prod_{j}a_{j}^{b_{j}}=1$, $|\det_{\mathbb{R}}S_{j}|=1$, and $c_{P_{\bullet}}>0$. The other factors are compact frame probability, the independent normalized block-shape measures, and probability on the shear quotient.

###### Proof.

Saturation and the Dedekind property give

$$L_{j}/L_{j-1}\text{ torsion-free}\ \Longrightarrow\ P_{j}\text{ projective}\ \Longrightarrow\ L_{j}\simeq L_{j-1}\oplus P_{j}.$$

Iterating gives a splitting compatible with the full flag. Isomorphisms of corresponding $P_{j}$ extend by direct sum to an automorphism of $L_{\rm std}$, which proves the classification. By the Steinitz classification,

$$P_{j}\simeq\mathcal{O}^{b_{j}-1}\oplus\mathfrak{a}_{j},\qquad\bigoplus_{j}P_{j}\simeq\mathcal{O}^{n}\ \Longleftrightarrow\ \prod_{j}[\mathfrak{a}_{j}]=1\quad\text{in }\operatorname{Cl}(\mathcal{O}).$$

Finiteness follows from $|\operatorname{Cl}(\mathcal{O})|<\infty$.

Choose the fractional ideal representatives so that $\prod_{j}\mathfrak{a}_{j}=\mathcal{O}$, by rescaling one of them by the inverse of a generator of their principal product. For the fixed block model $P_{j}=\mathcal{O}^{b_{j}-1}\oplus\mathfrak{a}_{j}$, let $h_{j}^{0}$ be its Minkowski covolume. Then

$$\prod_{j}h_{j}^{0}=\covol(\mathcal{O})^{n}\prod_{j}N\mathfrak{a}_{j}=\covol(L_{\rm std})=H_{\ell}.$$

Thus the fixed direct-sum model has the ambient covolume. Since each $S_{j}$ has real determinant of modulus one, its positive block scales satisfy

$$\prod_{j}a_{j}^{qb_{j}}=1\quad\Longleftrightarrow\quad\prod_{j}a_{j}^{b_{j}}=1.$$

In the $jl$ rectangle conjugation by $a=\operatorname{diag}(a_{j})$ has real determinant $(a_{j}/a_{l})^{qb_{j}b_{l}}$. Thus the parabolic modulus in the order $kaSu$ is their product. The prefix covolumes satisfy

$$H_{j}=\prod_{h\leq j}h_{h}^{0}a_{h}^{qb_{h}},\qquad d\log H_{j}=\sum_{h\leq j}qb_{h}\,d\log a_{h}.$$

On $\sum_{h}b_{h}\log a_{h}=0$, this linear change of variables has a fixed nonzero Jacobian in the first $\ell-1$ coordinates, absorbed in $c_{P_{\bullet}}$. Each norm-one block quotient has finite invariant mass by reduction theory and the unit theorem. The single global determinant constraint is exhausted by $\prod a_{j}^{b_{j}}=1$, leaving the block shapes independent. Normalizing the finite masses gives (2.4). ∎

## 3. Equidistribution above the chamber

### 3.1. Integration over the shears

Fix a tuple $P_{\bullet}$ in Lemma 2.3. The diagonal models are endomorphisms $A_{j}\in\End_{\mathcal{O}}(P_{j})$ with $\chi_{A_{j}}=p_{i(j)}$. A field frame identifies $P_{j}$ with a full lattice in $E_{j}=K[t]/p_{i(j)}$. Write

$$\displaystyle E_{j,\infty}^{1} \displaystyle=\{z\in E_{j,\infty}^{\times}:|N_{E_{j}/\mathbb{Q}}z|=1\}, \displaystyle U_{j} \displaystyle=\{z\in E_{j}^{\times}:zP_{j}=P_{j}\},$$

$$\displaystyle\Lambda_{jl} \displaystyle=\Hom_{\mathcal{O}}(P_{l},P_{j}), \displaystyle M_{jl} \displaystyle=\Lambda_{jl}\otimes_{\mathbb{Z}}\mathbb{R}.$$

The shear group $\mathcal{U}$ consists of block upper unitriangular matrices with $u_{jl}\in M_{jl}$. Its integral subgroup $\mathcal{U}_{\mathbb{Z}}$ has $u_{jl}\in\Lambda_{jl}$; give $\mathcal{U}/\mathcal{U}_{\mathbb{Z}}$ probability Haar measure.

###### Lemma 3.1 (Finite diagonal models and translation).

The diagonal tuples $A_{\bullet}$ have finitely many classes under $\prod_{j}\operatorname{Aut}_{\mathcal{O}}(P_{j})$. For each tuple, every $E_{j,\infty}^{1}/U_{j}$ is compact. The correspondence

$$A_{j}\longmapsto A_{j}+a_{ij}I$$

between a fixed primary factor and its translate preserves the integral centralizer, its compact-quotient volume, and the entry lattice $\Lambda_{jl}$.

###### Proof.

For $E=K[t]/p_{i}$, $R=\mathcal{O}[t]/p_{i}$, and a full $R$-lattice $I\subset E$, its maximal-order saturation $J=\mathcal{O}_{E}I$ satisfies

$$\mathfrak{f}J\subseteq I\subseteq J,\qquad\mathfrak{f}=(R:\mathcal{O}_{E}).$$

After scaling, $J$ ranges over a finite set $\mathcal{J}_{E}$ of ideal-class representatives. Thus

$$\#\big(\{I\}/E^{\times}\big)\leq\sum_{J\in\mathcal{J}_{E}}\#\{M\leq J/\mathfrak{f}J:\ M\text{ an }R\text{-submodule}\}<\infty.$$

The subcollection whose underlying $\mathcal{O}$-module is $P_{j}$ is finite as well. The multiplier order gives

$$R\subseteq(I:I)\subseteq\mathcal{O}_{E},\qquad U_{I}=(I:I)^{\times},\qquad[\mathcal{O}_{E}^{\times}:U_{I}]<\infty.$$

The unit theorem and this finite index imply compactness of $E_{\infty}^{1}/U_{I}$. Finally

$$h(A+aI)=(A+aI)h\ \Longleftrightarrow\ hA=Ah,\qquad\mathcal{O}[A+aI]=\mathcal{O}[A].$$

The underlying projective layers also agree. These identities prove all three invariances. ∎

In every unfolded model, give each compact centralizer quotient mass one and absorb its original volume into the model multiplier.

Let $A$ have diagonal blocks $A_{j}$ and upper entries $A_{jl}\in\Lambda_{jl}$; set $C=uAu^{-1}$. On $M_{jl}$ write

$$\displaystyle\mathcal{S}_{jl}v \displaystyle=vA_{l}-A_{j}v, \displaystyle V_{jl} \displaystyle=\ker\mathcal{S}_{jl}, \displaystyle W_{jl} \displaystyle=\operatorname{im}\mathcal{S}_{jl},$$

$$\displaystyle\pi_{jl} \displaystyle:M_{jl}=V_{jl}\oplus W_{jl}\longrightarrow V_{jl}, \displaystyle I_{jl} \displaystyle=\pi_{jl}\Lambda_{jl}, \displaystyle K_{jl} \displaystyle=V_{jl}\cap\Lambda_{jl}.$$

The projection is along $W_{jl}$, and measures satisfy $dC=dz\,dw$ in $V_{jl}\oplus W_{jl}$. The exceptional edges are $\mathcal{E}=\{(j,j+1):i(j)=i(j+1)\}$. Semisimplicity gives the displayed direct sum: after extending scalars, $\mathcal{S}_{jl}$ acts on each spectral block by an eigenvalue difference. Thus $V_{jl}=0$ for distinct primaries, and $V_{jl}\simeq E_{j,\infty}$ in fixed field frames for equal primaries. The two lattices $I_{jl}$ and $K_{jl}$ will play different roles in the proof.

###### Lemma 3.2 (Distribution of the upper blocks).

Fix the scales and the diagonal blocks $A_{j}$. Sum over cyclic block upper triangular matrices $A$ with these diagonal blocks and $A_{jl}\in\Lambda_{jl}$ for $j<l$. For every nonnegative Borel function $\Phi$ of the upper entries,

$$\int_{\mathcal{U}/\mathcal{U}_{\mathbb{Z}}}\ \sum_{A\ {\rm cyclic}}\Phi((uAu^{-1})_{jl})\,du=\int\Phi((C_{jl}))\prod_{j<l}d\nu_{jl}(C_{jl}).$$

For a single block abbreviate $(\Lambda_{jl},W_{jl},I_{jl})$ to $(\Lambda,W,I)$. Its measure is determined for nonnegative $\phi$ by

$$\nu_{jl}(\phi)=\begin{cases}\displaystyle\frac{1}{\covol\Lambda}\int\phi(C)\,dC,&(j,l)\notin\mathcal{E},\\[6.0pt] \displaystyle\frac{1}{\covol(\Lambda\cap W)}\sum_{z\in I\setminus\{0\}}\int_{W}\phi(z+w)\,dw,&(j,l)\in\mathcal{E}.\end{cases}$$

Heights of the prefix subspaces may be held fixed in this identity.

###### Proof.

*One block.*  For $\mathcal{S}=\mathcal{S}_{jl}$ one has $\mathcal{S}\Lambda\subseteq\Lambda$. Integration over the torus of shear entries pushes its probability to Haar probability on $W/(W\cap\Lambda)$. Indeed the image is a compact connected subgroup with Lie algebra $W$. If $t$ is the offset from shorter blocks, then for any nonnegative test $\phi$,

$$\int\sum_{b\in\Lambda}\phi(b+\mathcal{S}v+t)\,dv=\frac{1}{\covol(W\cap\Lambda)}\sum_{z\in I}\int_{W}\phi(z+\pi t+w)\,dw.$$

Indeed $\pi^{-1}(z)\cap\Lambda=b_{z}+(\Lambda\cap W)$ for any lift $b_{z}$, and for a period cell $\mathcal{P}_{W}$ one has

$$\int_{\mathcal{P}_{W}}\sum_{\lambda\in\Lambda\cap W}\phi(b_{z}+t+w+\lambda)\,\frac{dw}{\covol(\Lambda\cap W)}=\frac{1}{\covol(\Lambda\cap W)}\int_{W}\phi(z+\pi t+w)\,dw.$$

To disintegrate the unused shear coordinates, write $M=M_{jl}$, $V=V_{jl}$ and $K_{0}=V\cap\Lambda$. There is an exact sequence of tori

$$0\longrightarrow V/K_{0}\longrightarrow M/\Lambda\longrightarrow(M/V)/\operatorname{pr}_{M/V}\Lambda\longrightarrow 0.$$

Condition on the last coordinate. Each fiber is a translate of $V/K_{0}$ with Haar probability. Conditioning only on the value of $\mathcal{S}v\bmod(W\cap\Lambda)$ can leave several such fibers. Indeed, for the induced map $\overline{\mathcal{S}}:M/\Lambda\to W/(W\cap\Lambda)$,

$$\ker\overline{\mathcal{S}}\,/\,(V/K_{0})\ \simeq\ (W\cap\Lambda)/\mathcal{S}\Lambda,\qquad[v]\longmapsto[\mathcal{S}v].$$

For diagonal entries $0,2$ over $\mathbb{Z}$ this finite group has order two. Haar probability on the target still has total mass one. The higher-block calculation below conditions on the transverse coordinate in the exact sequence.

*The first superdiagonal.*  Here the offset is zero. For $p(t)=\sum_{k}p_{k}t^{k}$ on two equal-primary layers with diagonal blocks $A_{j},A_{l}$, the induced upper block is

$$Dp_{A_{j},A_{l}}(A_{jl})=\sum_{k\geq 1}p_{k}\sum_{r=0}^{k-1}A_{j}^{r}A_{jl}A_{l}^{k-1-r}.$$

For $A_{jl}=vA_{l}-A_{j}v$ this telescopes to $vp(A_{l})-p(A_{j})v=0$. For $A_{j}A_{jl}=A_{jl}A_{l}$ it equals $p^{\prime}(A_{j})A_{jl}$. Thus $Dp(A_{jl})=p^{\prime}(A_{j})\pi A_{jl}$. On a run of $e$ copies of $p$, identify the layers with $E=K[t]/p$ and put $\alpha=t\bmod p$. Each application of $p(A)$ lowers the filtration by at least one step. For $e\geq 2$, the map of the last layer to the first after $e-1$ steps is therefore multiplication by

$$(p^{\prime}(\alpha))^{e-1}z_{1}\cdots z_{e-1},\qquad z_{j}=\pi A_{j,j+1}\in E.$$

Since $p^{\prime}(\alpha)\neq 0$ and $E$ is a field, the primary minimal polynomial is $p^{e}$ exactly when every $z_{j}\neq 0$. For $e=1$ this condition is empty. Distinct primary components split over $K$ by Bézout’s identity. Applying the criterion to each run gives (3.1).

*The higher superdiagonals.*  Order the blocks by distance $h=l-j$. Use additive entry parallelepipeds for $u$, a fundamental domain by successive triangular reduction. Eliminate the output variables in *decreasing* distance. The identity $Cu=uA$ gives

$$C_{jl}=A_{jl}+u_{jl}A_{l}-A_{j}u_{jl}+\sum_{j<h<l}(u_{jh}A_{hl}-C_{jh}u_{hl}).$$

At distance $h\geq 2$, first integrate the distance-$h$ shear variables as in the one-block calculation. What remains for equal factors is a periodic function of the projected offsets in the torus $\mathbb{T}_{h}=\prod_{j}V_{j,j+h}/I_{j,j+h}$, the product running over the edges at this distance within a single run. Keep all shorter integral entries and the transverse parts of their shears fixed. The unused kernel coordinates $v_{j}\in V_{j,j+h-1}$ at distance $h-1$ leave all shorter outputs fixed. By the displayed recursion they translate the offsets by

$$(L_{h}v)_{j}=v_{j}z_{j+h-1}-z_{j}v_{j+1}.$$

For an integral intertwiner $v$, composition by $v$ preserves both the kernel and image summands of the Sylvester operator. For every conformable block $Z$ this gives $\pi(vZ)=v\pi(Z)$ and $\pi(Zv)=\pi(Z)v$. In particular,

$$L_{h}\Big(\prod_{j}K_{j,j+h-1}\Big)\ \subseteq\ \prod_{j}I_{j,j+h}.$$

The induced map of tori is onto. Given any $y=(y_{j})$ in the target vector space, set the last source variable to zero and solve, from right to left,

$$v_{j}=(y_{j}+z_{j}v_{j+1})z_{j+h-1}^{-1}.$$

Every $z_{j+h-1}\in E^{\times}$ is invertible at every infinite place. The real linear map is therefore onto and so is its quotient on tori.

It follows that for every nonnegative periodic $F$, with the shorter data held as specified,

$$\int F(t+L_{h}v)\,dv=\int_{\mathbb{T}_{h}}F(\xi)\,d\xi$$

in probability measures. Unfolding this last torus gives $dC/\covol\Lambda$, since $\covol\Lambda=\covol(W\cap\Lambda)\covol I$. This eliminates that entire distance jointly. The kernel variables just used have no effect on the next shorter outputs, and the longer outputs have already been integrated. Iteration leaves precisely the adjacent measures above. Tonelli’s theorem permits all these operations for nonnegative tests. ∎

###### Example (Three copies of $t^{2}+1$).

In the standard lattice take $J=\left(\begin{smallmatrix}0&-1\\ 1&0\end{smallmatrix}\right)$. The projection on commuting matrices is $Z\mapsto(Z-JZJ)/2$; its integral image is $\frac{1}{2}\mathbb{Z}[i]$, whereas the integral commuting matrices form $\mathbb{Z}[i]$. With three copies the sole higher offset is translated by $v_{12}z_{23}-z_{12}v_{23}$. The variables $v_{12},v_{23}$ have periods $\mathbb{Z}[i]$, and the target has periods $\frac{1}{2}\mathbb{Z}[i]$. For nonzero $z_{23}$, multiplication by $z_{23}$ maps the first torus onto the target. Its pushforward has total mass one, irrespective of its finite kernel. This is the reason that a third lattice index does not appear.

### 3.2. Averaging the entries on an equal-primary edge

For a number field $E$ write $m=[E:\mathbb{Q}]$ and $E_{\infty}^{1}=\{h\in E_{\infty}^{\times}:|Nh|=1\}$.

###### Lemma 3.3 (Averaging a field lattice).

Let $I\subset E$ be a full lattice stable under a finite-index subgroup $U\leq\mathcal{O}_{E}^{\times}$, and let $\varepsilon>0$. With $dh$ probability on $E_{\infty}^{1}/U$, define

$$\nu_{I,\varepsilon}=\frac{1}{\log(1+\varepsilon)}\int_{1}^{1+\varepsilon}\int_{E_{\infty}^{1}/U}\sum_{0\neq z\in I}\delta_{shz}\,dh\,\frac{ds}{s},\qquad b_{m,\varepsilon}=\frac{1-(1+\varepsilon)^{-m}}{m\log(1+\varepsilon)}.$$

Then $\nu_{I,\varepsilon}=\rho_{I}\,dx$, where

$$\lim_{M\to\infty}\operatorname*{ess\,sup}_{|Nx|\geq M}|\covol(I)\rho_{I}(x)-b_{m,\varepsilon}|=0,\qquad\|\rho_{I}\|_{\infty}\leq\frac{C}{\covol(I)}.$$

The density bound is uniform over finitely many homothety classes of $I$ for fixed $U,\varepsilon$. The convergence is asserted for each fixed lattice.

###### Proof.

Write $H=E_{\infty}^{1}$. Normalize Haar measure $dh_{0}$ on $H$ so that $H/U$ has mass one for counting measure on $U$. In coordinates $x=t^{1/m}h$, $t=|Nx|>0$, scaling additive volume gives $dx=\kappa_{U}\,dt\,dh_{0}$ for some $\kappa_{U}>0$. Let $A_{I}(y)=\#\{[z]\in(I\setminus 0)/U:|Nz|\leq y\}$ and $\alpha=(1+\varepsilon)^{-m}$. Unfolding each orbit, and putting $t=s^{m}|Nz|$, gives

$$\frac{ds}{s}=\frac{dt}{mt},\qquad\rho_{I}(x)=\frac{A_{I}(t)-A_{I}(\alpha t)}{m\kappa_{U}t\log(1+\varepsilon)}\quad\text{for almost every }x.$$

Indeed the shell from an orbit of norm $y$ is $y\leq t\leq y/\alpha$; its endpoints are null.

Choose a bounded logarithmic unit parallelepiped and representatives for its finite torsion action on the signs and phases. Restricting $0<t\leq 1$ to these representatives gives a bounded fundamental region $\mathcal{F}$ with null boundary and $\vol\mathcal{F}=\kappa_{U}$. The radii at the infinite places are all bounded multiples of $t^{1/m}$, so the only extra limiting point at $t=0$ is the origin. Dilation of this region gives

$$A_{I}(y)=\#\big((I\setminus 0)\cap y^{1/m}\mathcal{F}\big)=\frac{\kappa_{U}}{\covol I}\,y+o_{I}(y).$$

Substitution gives $\covol(I)\rho_{I}(x)\to(1-\alpha)/(m\log(1+\varepsilon))$ uniformly away from shell endpoints as $t\to\infty$. Since $I$ has bounded denominators, the nonzero absolute norms on $I$ have a positive lower bound. The shell formula is therefore bounded also for bounded $t$. Finally $\rho_{\lambda I}(x)=|N\lambda|^{-1}\rho_{I}(x/\lambda)$ and $\covol(\lambda I)=|N\lambda|\covol I$ for $\lambda\in E^{\times}$, which proves the asserted uniform bound. ∎

### 3.3. The continuous integral and comparison of edge measures

First compute the scaled measure on one diagonal block. Then combine the blocks and integrate the flag heights. In both lemmas $\|\cdot\|$ denotes the product Frobenius norm and $\eta_{b}$ denotes the compact average of strictly upper triangular entry measure in size $b$, as in the introduction.

###### Lemma 3.4 (Limit of a simple diagonal orbit).

Fix a diagonal model $A$ of size $b$ with irreducible characteristic polynomial over $K$. Let $d\omega_{A}(S)$ be its unfolded shape measure, including the compact arithmetic centralizer quotient, and let $dk_{b}$ be compact frame probability. Put

$$\sigma_{A,T}(\phi)=T^{-qD_{b}}\int\phi(k_{b}SAS^{-1}k_{b}^{-1}/T)\,dk_{b}\,d\omega_{A}(S).$$

There is $c_{A}>0$ such that $\sigma_{A,T}\to c_{A}\eta_{b}$ vaguely. More precisely, for $T\geq 2$ and Lipschitz $\phi$ supported on $\{\|Y\|\leq M\}$,

$$\big|\sigma_{A,T}(\phi)-c_{A}\eta_{b}(\phi)\big|\ll_{A,M}T^{-1}\big(\|\phi\|_{\infty}+\operatorname{Lip}\phi\big).$$

###### Proof.

*The spectral rectangles.*  At a complex place choose one-dimensional spectral blocks. At a real place choose a real line for each real root and a real plane for each conjugate pair. These spectral blocks have disjoint spectra. In local coordinates $kmu^{\prime}=kum$, conjugation $u=mu^{\prime}m^{-1}$ absorbs the parabolic modulus in $du$. More explicitly, if $P=MN$ is the block parabolic and $\delta_{P}(m)=|\det(\operatorname{Ad}(m)|_{\operatorname{Lie}N})|$, then

$$du=\delta_{P}(m)\,du^{\prime},\qquad dk\,\delta_{P}(m)\,dm\,du^{\prime}=dk\,du\,dm$$

up to a fixed constant. The centralizer in the global determinant-modulus-one group has compact arithmetic quotient. Positive scalar multiples can impose the global modulus constraint without changing a conjugate. These choices contribute fixed factors to the orbital measure.

For the resulting diagonal spectral blocks $B_{r}$ of sizes $h_{r}$, the identity $Cu=u\operatorname{diag}(B_{r})$ gives, for $r<s$,

$$C_{rs}=u_{rs}B_{s}-B_{r}u_{rs}-\sum_{r<j<s}C_{rj}u_{js}.$$

In increasing order of $s-r$ this is triangular with diagonal $\mathcal{S}_{rs}:V\mapsto VB_{s}-B_{r}V$. Over $K_{v}$ its determinant is $\prod_{\lambda\in\mathrm{spec}B_{r},\ \mu\in\mathrm{spec}B_{s}}(\mu-\lambda)$, with algebraic multiplicities. It is nonzero and constant on the block orbits. Thus changing from $u_{rs}$ to $C_{rs}/T$ supplies Lebesgue measure and the power $T^{q_{v}h_{r}h_{s}}$ per rectangle.

*A real conjugate pair.*  For a real pair $\alpha\pm i\beta$, put $a=|\beta|/T$ and $x=ae^{2t}$, $t\geq 0$. The polar integration formula (see [6, (3.7)–(3.8)]) gives

$$T^{-1}\sinh(2t)\,dt=\frac{1}{4|\beta|}\,\mathbf{1}_{x\geq a}(1-a^{2}/x^{2})\,dx.$$

The diagonal entries of the scaled block are $\alpha/T$; its off-diagonal entries are $-\operatorname{sgn}(\beta)x$ and $\operatorname{sgn}(\beta)a^{2}/x$. Hence the displacement from its limiting triangular block is $O_{A}(T^{-1})$ since $a^{2}/x\leq a$. The radial density has error

$$\int_{0}^{\infty}\big|1-\mathbf{1}_{x\geq a}(1-a^{2}/x^{2})\big|\,dx=a+\int_{a}^{\infty}a^{2}x^{-2}\,dx=2a.$$

An orthogonal reflection supplies the opposite sign under compact averaging; the intervening rectangles have invariant Lebesgue measure. Real singletons and complex diagonal eigenvalues have displacement $O_{A}(T^{-1})$ as well.

*The orbital limit.*  The local exponents add to

$$\displaystyle\sum_{r<s}h_{r}h_{s}+c \displaystyle=D_{b} \displaystyle(v\text{ real, }c\text{ conjugate pairs}),$$

$$\displaystyle 2\sum_{r<s}1 \displaystyle=2D_{b} \displaystyle(v\text{ complex}),$$

$$\displaystyle\sum_{v}q_{v}D_{b} \displaystyle=qD_{b}.$$

The limiting coordinates fill a strictly upper triangular matrix in a compact frame. On a fixed matrix ball all free coordinates are bounded. Telescoping the radial densities and then moving the test argument gives

$$|\sigma_{A,T}(\phi)-c_{A}\eta_{b}(\phi)|\leq\underbrace{C_{A,M}T^{-1}\|\phi\|_{\infty}}_{\text{density error}}+\underbrace{C_{A,M}T^{-1}\operatorname{Lip}\phi}_{\text{displacement error}}.$$

All Jacobian constants are positive. The same coordinates give $\sup_{T\geq 2}\sigma_{A,T}(\{\|Y\|\leq M\})<\infty$. Uniform Lipschitz approximation on compact sets now proves vague convergence. ∎

Fix the tuple of layers and diagonal models, denoted by $\mathfrak{m}$. In the flag coordinates of (2.4) write $aS=\operatorname{diag}(a_{j}S_{j})$, $C_{jj}=A_{j}$, $C_{lj}=0$ for $j<l$. For a product of entry measures $d\nu$ put

$$\displaystyle Y_{T} \displaystyle=T^{-1}k(aS)C(aS)^{-1}k^{-1},$$

$$\displaystyle\mathcal{I}_{T}(B;\Omega_{1};d\nu) \displaystyle=\int\mathbf{1}_{\Omega_{1}}(x_{T})B(Y_{T})\,d\nu\,\prod_{j<l}(a_{j}/a_{l})^{qb_{j}b_{l}}\prod_{j<\ell}d\log H_{j}\,dk\,\prod_{j}d\omega_{j}.$$

A fixed model multiplier is understood. Use $\mathcal{I}_{T}$ for $d\nu=\prod d\nu_{jl}$ from (3.1), and $\mathcal{I}_{T}^{0}$ for $d\nu=\prod dC_{jl}/\covol\Lambda_{jl}$. No ideal cuts have yet been imposed.

###### Lemma 3.5 (Factorization of the continuous integral).

For each $\mathfrak{m}$ there are locally finite positive measures $\beta_{T,\mathfrak{m}}$, independent of the heights, such that for bounded measurable $\Omega_{1}\subset\mathcal{H}$ and bounded Borel $B$ of compact support,

$$\mathcal{I}_{T}^{0}(B;\Omega_{1})=S(T)|\Omega_{1}|\beta_{T,\mathfrak{m}}(B).$$

Moreover, $\beta_{T,\mathfrak{m}}\to c_{\mathfrak{m}}\eta_{n}$ vaguely for some $c_{\mathfrak{m}}>0$, and $\sup_{T\geq 2}\beta_{T,\mathfrak{m}}(\{\|Y\|\leq M\})<\infty$. When $\ell=1$, $dx$ is point mass on the single height.

###### Proof.

For $j<l$ write $Z_{jl}=T^{-1}(a_{j}/a_{l})S_{j}C_{jl}S_{l}^{-1}$. Since $|\det_{\mathbb{R}}S_{j}|=|\det_{\mathbb{R}}S_{l}|=1$, the height-dependent Jacobians cancel:

$$\prod_{j<l}(a_{j}/a_{l})^{qb_{j}b_{l}}\,dC_{jl}=T^{q\sum_{j<l}b_{j}b_{l}}\prod_{j<l}dZ_{jl}.$$

For $j<\ell$ the centered flag coordinates satisfy

$$\log H_{j}=(\log T)\big(\textstyle\sum_{k\leq j}x_{k}+Q(r_{j})\big)+(j/\ell)\log H_{\ell},\qquad\prod_{j<\ell}d\log H_{j}=(\log T)^{\ell-1}\,dx.$$

The derivative matrix in $x_{1},\ldots,x_{\ell-1}$ is lower triangular. Since $D_{n}=\sum_{j<l}b_{j}b_{l}+\sum_{j}D_{b_{j}}$, what remains after division by $S(T)$ is $dx$ times the image measure on $Y=kZk^{-1}$ specified by

$$Z_{jj}=T^{-1}S_{j}A_{j}S_{j}^{-1},\qquad dk\,\prod_{j}T^{-qD_{b_{j}}}d\omega_{j}(S_{j})\prod_{j<l}\frac{dZ_{jl}}{\covol\Lambda_{jl}}.$$

Include the fixed model multiplier in this image measure to obtain $\beta_{T,\mathfrak{m}}$ and (3.2).

Insert independent compact rotations on the diagonal layers. The simultaneous changes $Z_{jl}\mapsto k_{j}Z_{jl}k_{l}^{-1}$ and $k\mapsto k\operatorname{diag}(k_{j})^{-1}$ preserve the measures. Lemma 3.4 now applies independently to each diagonal block. On a bounded ball all the rectangles are bounded and each diagonal measure has uniformly bounded mass. Products therefore converge on continuous compact tests (first use finite sums of product tests, then uniform approximation on the bounding compact set). The within-layer and between-layer entries fill all strictly upper triangular coordinates. This identifies the limit as $c_{\mathfrak{m}}\eta_{n}$ and gives the asserted ball bound. ∎

The identity (3.2) holds for Borel tests at each $T$. The angular limit requires a continuity condition. For example, if $K=\mathbb{Q}$, $A$ has polynomial $t^{2}+1$, and $\Omega=\{Y:Y^{2}=0,\ \|Y\|_{\mathrm{F}}\leq 1\}$, then

$$\det(SAS^{-1}/T)=T^{-2}\quad\Longrightarrow\quad\sigma_{A,T}(\Omega)=0,\qquad\eta_{2}(\Omega)=\int_{-1}^{1}du=2.$$

We now compare the original edge measures with the continuous integral on the chamber interior.

###### Lemma 3.6 (Replacing the adjacent edge measures).

For $\Omega_{0}\subset\operatorname{relint}P$ compact and $B\in C_{c}$ of regular compact support,

$$\lim_{T\to\infty}\frac{\mathcal{I}_{T}(B;\Omega_{0})-\mathcal{I}_{T}^{\,0}(B;\Omega_{0})}{S(T)}=0.$$

For a bounded Borel region $\Omega$, write $\mathcal{R}_{s}$ for multiplication of each exceptional block by $s_{jl}\in[1/2,2]$, leaving all other blocks fixed. In frames adapted to the flag the enlarged region is

$$\Omega^{+}=\overline{\{\,k\,\mathcal{R}_{s}(C)\,k^{-1}:C\text{ block upper triangular},\ kCk^{-1}\in\Omega,\ k\in\textstyle\prod_{v}\mathcal{K}_{v}\,\}}.$$

For any bounded Borel range $\Omega_{1}$ of height coordinates one has

$$\mathcal{I}_{T}(\mathbf{1}_{\Omega};\Omega_{1})\ \leq C\,\mathcal{I}_{T}^{\,0}(\mathbf{1}_{\Omega^{+}};\Omega_{1}).$$

The domination holds before integration in the remaining orbital shapes.

###### Proof.

*Independent ratios.*  Fix the orbit coordinates, and replace the unit groups in each run by a common finite-index subgroup $U$, using probability on the finite covers. Write its independent centralizer variables as $h_{j}\in E_{\infty}^{1}/U$. In an ordinary upper entry the action $C_{jl}\mapsto h_{j}C_{jl}h_{l}^{-1}$ has real Jacobian one. In (3.1) it preserves $W$, with Jacobian one there too: on the projected space it acts by multiplication by $h_{j}/h_{l}$, of norm one. Hence after changes of the integration variables the only remaining dependence is through the successive ratios on adjacent equal-primary edges. Writing $r_{j}=h_{j}/h_{j+1}$ gives the mutually inverse Haar-preserving maps

$$(h_{1},\ldots,h_{e})\longleftrightarrow(r_{1},\ldots,r_{e-1},h_{e}),\qquad h_{j}=r_{j}\cdots r_{e-1}h_{e},\qquad\prod_{j=1}^{e}dh_{j}=dh_{e}\prod_{j<e}dr_{j}.$$

Thus the ratios are independent after the ordinary entries and the $W$-coordinates have been integrated, with the orbital shapes still fixed.

*An upper bound before taking limits.*  Use independent real dilations $s_{e}\in[1,1+\varepsilon]$ on the entire physical block at each exceptional edge $e$, with $ds_{e}/(s_{e}\log(1+\varepsilon))$. Write $\mathcal{I}_{T,\varepsilon}$ for the integral with these dilations inserted. They commute with the block shape maps. In the decomposition $V_{e}\oplus W_{e}$, put $m_{e}=[E_{e}:\mathbb{Q}]$, $w_{e}=\dim_{\mathbb{R}}W_{e}$. Changing variable in $W_{e}$ multiplies the measure by $s_{e}^{-w_{e}}$. Relative to ordinary entry measure, the resulting density in the other coordinate is

$$r_{e,\varepsilon}(z)=\covol(I_{e})\rho_{e,\varepsilon}^{\,W}(z),\qquad(1+\varepsilon)^{-w_{e}}\rho_{I_{e}}(z)\leq\rho_{e,\varepsilon}^{\,W}(z)\leq\rho_{I_{e}}(z),$$

using the density of Lemma 3.3 with this $\varepsilon$. Here $\covol\Lambda_{e}=\covol(\Lambda_{e}\cap W_{e})\covol(I_{e})$. For $\varepsilon=1$ the product over edges is bounded by a model constant. For $Y\in\Omega$ every dilated image is in $\Omega^{+}$. Thus for every height range $\Omega_{1}$

$$\mathcal{I}_{T}(\mathbf{1}_{\Omega};\Omega_{1})\leq\mathcal{I}_{T,1}(\mathbf{1}_{\Omega^{+}};\Omega_{1})\leq C\,\mathcal{I}_{T}^{0}(\mathbf{1}_{\Omega^{+}};\Omega_{1}).$$

These inequalities apply with the other orbital shapes fixed. Applying Lemma 3.5 to a ball containing $\Omega^{+}$ now gives the bound $O_{M}(|\Omega_{1}|S(T))$ for $\Omega\subseteq\{\|Y\|\leq M\}$, uniformly in the measurable height range. The enlargement is essential even in the standard block for $K=\mathbb{Q},\ f=t^{2}$, where the original measure $\sum_{a\in\mathbb{Z}\setminus\{0\}}\delta_{a}$ charges the Lebesgue-null set $\{1\}$.

*Uniformity in the shapes.*  For the asymptotic one must guarantee that every projected norm is large in the original field coordinates, even for unbounded orbital shapes. In a fixed integral model the absolute real determinant of the two-layer map $p_{i}(X)$ is

$$c_{j}|Nz|\,(H_{j}/H_{j-1})/(H_{j+1}/H_{j}),\qquad c_{j}>0.$$

This identity is a determinant identity for an arbitrary real upper block: its commutator part is killed and $p_{i}^{\prime}(A_{j})$ on the intertwiner part is invertible. It continues to hold on all the continuously filled fibers. On a regular compact support the same physical determinant is comparable to $T^{qd^{2}}$, as in (2.2). For nonempty $\Omega_{0}$ and $\mathcal{E}$, set

$$2\gamma=\min_{\begin{subarray}{c}x\in\Omega_{0}\\ (j,j+1)\in\mathcal{E}\end{subarray}}(x_{j+1}-x_{j})>0.$$

The two determinant formulas imply, uniformly in the orbital shapes,

$$\log|Nz|=(x_{j+1}-x_{j})\log T+O(1)\geq 2\gamma\log T-O(1),\qquad|Nz|\gg T^{2\gamma}.$$

If $\Omega_{0}$ is empty both integrals vanish. If $\mathcal{E}$ is empty their entry measures coincide. The determinant calculation applies to every ordinary block in the support of the smoothed physical test as well. The transverse Jacobian also identifies the limiting density for fixed $\varepsilon$. Suppress the edge index. Put $t=|Nz|$, $\alpha=(1+\varepsilon)^{-m}$ and $A_{I}(y)=\#\{[z^{\prime}]\in(I\setminus 0)/U:|Nz^{\prime}|\leq y\}$. An orbit of norm $y$ contributing at $t$ has $s=(t/y)^{1/m}$. In the shell calculation of Lemma 3.3 its extra weight is $s^{-w}=(y/t)^{w/m}$. Away from the null set of endpoints,

$$\frac{\rho^{W}_{e,\varepsilon}(z)}{\rho_{I}(z)}=\frac{\displaystyle\int_{(\alpha t,t]}(y/t)^{w/m}\,dA_{I}(y)}{A_{I}(t)-A_{I}(\alpha t)}\ \longrightarrow\ \frac{\displaystyle\int_{\alpha}^{1}u^{w/m}\,du}{1-\alpha}.$$

Indeed $A_{I}(y)=c_{I}y+o(y)$ implies uniform convergence $A_{I}(tu)/t\to c_{I}u$ on $[\alpha,1]$. Writing $r=w/m$, partial summation yields

$$\displaystyle t^{-1}\!\int_{(\alpha t,t]}(y/t)^{r}\,dA_{I}(y) \displaystyle=\frac{A_{I}(t)}{t}-\alpha^{r}\frac{A_{I}(\alpha t)}{t}-r\int_{\alpha}^{1}u^{r-1}\frac{A_{I}(tu)}{t}\,du$$

$$\displaystyle\longrightarrow c_{I}\left(1-\alpha^{r+1}-r\int_{\alpha}^{1}u^{r}\,du\right)=c_{I}\int_{\alpha}^{1}u^{r}\,du.$$

The integral term is zero when $r=0$. Multiplying by $b_{m,\varepsilon}$ from Lemma 3.3 gives

$$r_{e,\varepsilon}(z)=b_{m+w,\varepsilon}+o(1),\qquad b_{k,\varepsilon}=\frac{1-(1+\varepsilon)^{-k}}{k\log(1+\varepsilon)}.$$

The error is uniform almost everywhere on the support under consideration since $t\gg T^{\gamma}$. With $b_{\mathfrak{m},\varepsilon}=\prod_{e\in\mathcal{E}}b_{m_{e}+w_{e},\varepsilon}$, the product density and (3.2) therefore give, for fixed $\varepsilon,\Omega_{0}$,

$$\mathcal{I}_{T,\varepsilon}(B;\Omega_{0})=b_{\mathfrak{m},\varepsilon}\mathcal{I}_{T}^{0}(B;\Omega_{0})+o(S(T)).$$

*Removing the smoothing.*  Let the support of $B$ lie in $\|Y\|\leq M$, for the product Frobenius norm, and let $\omega_{B}(t)=\sup_{\|Y-Y^{\prime}\|\leq t}|B(Y)-B(Y^{\prime})|$. In an orthonormal flag frame, distinct blocks are orthogonal for this norm. For $0<\varepsilon\leq 1$, if $B(Y)$ or its dilated value is nonzero, then $\|Y\|\leq M$ and the physical displacement is at most $M\varepsilon$. The rough bound above therefore gives

$$S(T)^{-1}|\mathcal{I}_{T}(B;\Omega_{0})-\mathcal{I}_{T,\varepsilon}(B;\Omega_{0})|\leq C_{M,\Omega_{0}}\,\omega_{B}(M\varepsilon).$$

Combine this inequality with the fixed-width formula to obtain

$$\limsup_{T\to\infty}\frac{|\mathcal{I}_{T}(B;\Omega_{0})-\mathcal{I}_{T}^{0}(B;\Omega_{0})|}{S(T)}\leq C_{M,\Omega_{0}}\big[\omega_{B}(M\varepsilon)+\|B\|_{\infty}|1-b_{\mathfrak{m},\varepsilon}|\big].$$

Each $b_{k,\varepsilon}\to 1$ as $\varepsilon\downarrow 0$, so the right side tends to zero. The same estimates allow a bounded measurable factor of $x$ on $\Omega_{0}$: fixed block dilations preserve $x$, and the error bounds acquire only the supremum of that factor. ∎

### 3.4. The joint measure after averaging the ambient lattice

We now retain the ambient lattice as a variable. This permits localization at the free lattice in Section 4.

###### Definition 3.A (Truncated counting measure).

For $T>1,\ c>0$ define a measure on $\mathcal{X}\times M_{n}(K_{\infty})\times\mathcal{H}$ by

$$\displaystyle P^{f}_{T,c}(\Phi) \displaystyle=\frac{1}{S(T)}\int_{\mathcal{X}}\sum_{\begin{subarray}{c}X\in\End_{\mathcal{O}}(L)\\ \min_{X}=\chi_{X}=f\end{subarray}}\mathbf{1}_{\{h_{F}(L,X)\geq c\ \forall\,0<F<A\}}$$

$$\displaystyle\cdot\Phi\big(L,X/T,x_{T}(L,X)\big)\,d\mu(L).$$

Here $x_{T}(L,X)$ is given by the formula in Section 1.2 with $L$ as ambient lattice. Omitting the third argument of a test denotes the $(L,Y)$-marginal, $Y=X/T$. The measure for $g$ uses its separated ordering.

###### Proposition 3.7 (The averaged distribution).

Put $P_{f}=P,\ P_{g}=Z$, and fix $c>0$ sufficiently small for localization at $\mathcal{O}^{n}$. There is one constant $A_{0}>0$ such that for $\xi\in\{f,g\}$, bounded continuous $\psi$, and continuous $B$ of regular compact support,

$$\lim_{T\to\infty}P^{\xi}_{T,c}\big(\psi(x_{T})B(Y)\big)=A_{0}\!\left(\int_{P_{\xi}}\psi(x)\,dx\right)\eta_{n}(B).$$

In particular, the marginal limit is $A_{0}\vol(P_{\xi})\eta_{n}$ on regular tests.

###### Proof.

*Equality of the two continuous constants.*  Fix a tuple of projective layers in Lemma 3.5. The bijection of diagonal models is $A_{j}\mapsto A_{j}+a_{ij}1$. Their integral centralizers, entry lattices, and Haar measures coincide. In the coordinates of (3.2) the two angular matrices differ by

$$T^{-1}k\,\operatorname{diag}(a_{ij}1_{b_{j}})_{j}\,k^{-1}.$$

Thus their integrals of $B$ differ by at most $C_{M}\omega_{B}(C/T)$, by the uniform ball bound there. Both have limit $c_{\mathfrak{m}}\eta_{n}(B)$. Summing over the finite models gives $A_{0}=\sum_{\mathfrak{m}}c_{\mathfrak{m}}>0$. The companion model on free layers ensures that the sum is nonempty.

*Recovering the whole chamber.*  Fix $0<\delta<1$, and take $K_{\xi,\delta}=\{x\in P_{\xi}:\operatorname{dist}(x,\partial_{\mathcal{H}}P_{\xi})\geq\delta\}$. On this interior range Corollary 2.2 removes the proper-ideal cuts on the original configurations. Lemma 3.6 then replaces their edge measures, also in the presence of $\psi(x)$; in the separated case they are ordinary from the outset. By the exact height factorization (3.2), the normalized contribution of each model tends to

$$c_{\mathfrak{m}}\eta_{n}(B)\int_{K_{\xi,\delta}}\psi(x)\,dx.$$

For the remaining original configurations with $B(Y)\neq 0$, the same corollary gives $\operatorname{dist}(x,P_{\xi})\leq C/\log T$. Remove the cuts for an upper bound. The rough inequality of Lemma 3.6 and (3.2) bound the mass per unit $dx$ by a constant on the enlarged ball. Let $P_{\xi}^{+h}=\{x\in\mathcal{H}:\operatorname{dist}(x,P_{\xi})\leq h\}$. Its finitely many faces have bounded area in a fixed neighborhood, so, for $\ell>1$,

$$\big|P_{\xi}^{+C/\log T}\setminus K_{\xi,\delta}\big|\ll_{P_{\xi}}\delta+1/\log T.$$

Consequently

$$\limsup_{T\to\infty}\left|P^{\xi}_{T,c}(\psi B)-A_{0}\eta_{n}(B)\int_{P_{\xi}}\psi\,dx\right|\ll_{B,K,f,g}\|\psi\|_{\infty}\delta.$$

Let $\delta\downarrow 0$. If $\ell=1$, use the entire one-point chamber from the start. ∎

## 4. From a random lattice to the free lattice

Proposition 3.7 determines the height and matrix marginal of the measure in Definition 3.A. To recover the value at $\mathcal{O}^{n}$, we keep the lattice as a coordinate of the measure. A short vector detects escape from compact sets. A vector near the kernel of $Y_{v}^{\,n-1}$ detects the proper homogeneous measures that could survive in the limit.

### 4.1. A uniform bound for vectors generating an ideal

Fix an integral conjugacy class of cyclic matrices with polynomial $f$. In the model $A=K[t]/(f)$, a representative gives a full $R=\mathcal{O}[t]/(f)$-lattice $M_{*}$. Fix the reference frame identifying it with the free lattice in physical coordinates. For $0<F\lhd A$, define

$$M_{F}=M_{*}\cap F,\quad{\rm Gen}_{M_{*}}(F)=\{w\in M_{F}:Aw=F\},\quad h_{F}(g)=\covol_{gF_{\infty}}(gM_{F}),\quad N=qn.$$

With $J=\operatorname{rad}A$, the radical layer is $W=JF$ and the top quotient is $F/JF$. In particular $h_{A}(g)=\covol(\mathcal{O}^{n})$ since $|\det_{\mathbb{R}}g|=1$ in the reference frame.

###### Lemma 4.1 (Class-uniform density for marked generators).

For every class lattice $M_{*}$ there is a probability average over multiplication operators $\xi\in A_{\infty}^{\times}$, depending on the class but independent of $F$ and $g$, with the following property. For every ideal $0<F\leq A$, every frame $g\in G$, and every Borel $\Omega\subset gF_{\infty}$,

$$\mathbb{E}_{\xi}\!\sum_{w\in{\rm Gen}_{M_{*}}(F)}{\bf 1}_{\Omega}(g\xi w)\ \leq\ \frac{C(K,f)}{h_{F}(g)}\vol_{gF_{\infty}}(\Omega).$$

If $d_{\xi}=|\det_{\mathbb{R}}\xi|^{1/N}$ and $\widehat{\xi}=\xi/d_{\xi}$, one may arrange simultaneously

$$1\leq d_{\xi}\leq 2,\qquad 2^{-N}\leq\frac{h_{F}(g\widehat{\xi})}{h_{F}(g)}\leq 2^{N}\quad(0<F\leq A).$$

###### Proof.

*A quotient with one field coordinate per active primary.*  Write $A=\prod_{i}E_{i}[\epsilon_{i}]/(\epsilon_{i}^{e_{i}})$ using a separable $K$-algebra section of the semisimple quotient, and let $J$ be the radical. For $F$ set

$$W=JF,\quad V=F/W,\quad M_{W}=M_{*}\cap W,\quad\overline{M}=M_{F}/M_{W}.$$

With the induced subspace and quotient volumes,

$$h_{F}(g)=\covol(gM_{W})\covol(\overline{gM_{F}}).$$

Indeed $F=\prod_{i}\epsilon_{i}^{k_{i}}A_{i}$ for unique $0\leq k_{i}\leq e_{i}$, where $A_{i}=E_{i}[\epsilon_{i}]/(\epsilon_{i}^{e_{i}})$. Put $\ell_{i}=e_{i}-k_{i}$ and $\mathcal{J}_{F}=\{i:\ell_{i}>0\}$. Taking the coefficient of $\epsilon_{i}^{k_{i}}$ gives

$$F/JF\simeq\prod_{i\in\mathcal{J}_{F}}E_{i},\qquad Aw=F\ \Longleftrightarrow\ [\epsilon_{i}^{k_{i}}]w_{i}\neq 0\quad(i\in\mathcal{J}_{F}).$$

Indeed $w_{i}=\epsilon_{i}^{k_{i}}u_{i}$ generates the $i$th ideal exactly when the constant coefficient of $u_{i}$ is a unit of the field $E_{i}$.

*Exact conditional density along $W$.*  Average over the unipotent group $1+J_{\infty}$ modulo its periods preserving $M_{*}$, with probability Haar measure. It is a compact quotient: the logarithm identifies this abelian group with $J_{\infty}$, and exponentials of a sufficiently divisible full integral lattice in the radical of $R$ preserve $M_{*}$, together with their inverses. For a fixed generating top vector the lifts form a coset of $M_{W}$. If $w$ is one lift, $J_{\infty}w=W_{\infty}$. Therefore $1+J_{\infty}$ acts transitively on the affine fiber, preserving its Lebesgue measure. The averaged counting measure there is a multiple of Lebesgue measure.

To compute the multiple, let $k=\dim_{\mathbb{R}}W_{\infty}>0$, $h_{W}=\covol(gM_{W})$, and choose bounded representatives of the compact unipotent quotient for this class. Their affine lattices have fundamental cells of some common diameter $D_{*}$, and all have covolume $h_{W}$ since $u|_{W_{\infty}}$ is unipotent. If $n_{u}(R)$ counts a ball of radius $R>D_{*}$ in the affine fiber, the fundamental-cell inclusions give

$$v_{k}(R-D_{*})^{k}\leq h_{W}n_{u}(R)\leq v_{k}(R+D_{*})^{k},\qquad\lim_{R\to\infty}\frac{\mathbb{E}_{u}n_{u}(R)}{v_{k}R^{k}}=h_{W}^{-1},$$

where $v_{k}$ is unit ball volume. Transitivity makes this the density on the entire fiber. If $k=0$, the fiber is a singleton of mass one. In particular, for a generating top vector $\bar{w}_{0}$ and a lift $w_{0}$,

$$\int_{\mathcal{U}_{*}}\sum_{w\in w_{0}+M_{W}}\phi(guw)\,du=\frac{1}{\covol(gM_{W})}\int_{gw_{0}+gW_{\infty}}\phi(y)\,dy,$$

where $\mathcal{U}_{*}=(1+J_{\infty})/\operatorname{Stab}_{1+J_{\infty}}(M_{*})$ has mass one. This formula is applied before averaging over the field coordinates.

*Uniform upper density on $V$.*  In the field coordinates write $I_{i}$ for the projection of $\overline{M}$ to the $i$th active factor. There exists an integer $b\geq 1$, depending on $R$ alone, with $b\prod_{i}\mathcal{O}_{E_{i}}\subset R$ in the chosen semisimple section: clear the denominators of an integral basis once. Applying the multiples of the primary idempotents to $M_{F}$ gives

$$b\prod_{i\ {\rm active}}I_{i}\ \subseteq\ \overline{M}\ \subseteq\ \prod_{i\ {\rm active}}I_{i}.$$

Each $I_{i}$ is stable under the fixed order generated by the image of $t$ on that layer. After scaling, the maximal-order saturation has one of finitely many ideal-class models. The conductor then leaves only finitely many possibilities for $I_{i}$. For $u_{i}\in\mathcal{O}_{E_{i}}^{\times}$, $u_{i}\equiv 1\bmod b\mathcal{O}_{E_{i}}$, the embedded multiplier and its inverse belong to $R$:

$$(1,\ldots,u_{i},\ldots,1)=1+\varepsilon^{(i)}(u_{i}-1)\in R,\qquad(1,\ldots,u_{i}^{-1},\ldots,1)\in R.$$

Here $\varepsilon^{(i)}$ is the primary idempotent. Thus each multiplier preserves every $R$-lattice $M_{*}$. Let $U_{i}$ be these congruence-unit groups. Use bounded measurable representatives of each compact quotient and take the single product probability

$$\xi=u\,(s_{i}h_{i})_{i},\qquad du\prod_{i}\left(dh_{i}\,\frac{ds_{i}}{s_{i}\log 2}\right),\qquad u\in\mathcal{U}_{*},\quad h_{i}\in E_{i,\infty}^{1}/U_{i},\quad 1\leq s_{i}\leq 2.$$

All factors commute. A change of representative permutes the vectors being summed. This law uses the full primary list and is chosen before $g$ or $F$.

To bound the sum over generating top vectors, enlarge it to the product of the sums over $I_{i}\setminus 0$. Lemma 3.3 bounds the product density by a constant times $1/\covol(\prod I_{i})$ in model coordinates. Since the index of $\overline{M}$ in this product is at most $b^{\dim_{\mathbb{R}}V_{\infty}}$, the bound is at most $C/\covol(\overline{M})$. Under any change to a physical quotient frame, reciprocal covolume and density acquire the same Jacobian. On $W_{\infty}$ the norm-one multipliers have determinant of absolute value one; the $s_{i}$ have determinant at least one. Thus the conditional density along $W$ remains at most $1/\covol(gM_{W})$. Let $\pi:gF_{\infty}\to gF_{\infty}/gW_{\infty}$ be the quotient map and use quotient Lebesgue measure $d\bar{y}$. For every nonnegative Borel test $\phi$ the two density bounds give

$$\mathbb{E}_{\xi}\sum_{Aw=F}\phi(g\xi w)\leq\frac{C}{\covol(\overline{gM_{F}})\,\covol(gM_{W})}\int\!\int_{\pi^{-1}(\bar{y})}\phi(y)\,dy_{W}\,d\bar{y}=\frac{C}{h_{F}(g)}\int_{gF_{\infty}}\phi(y)\,dy.$$

Here the sum runs over $w\in M_{F}$. Taking $\phi=\mathbf{1}_{\Omega}$ gives (4.1). For clarity, let $C_{i}\geq 1$ bound $\covol(I_{i})\|\rho_{I_{i}}\|_{\infty}$ over the finite list of homothety classes at primary $i$ for the fixed smoothing interval $[1,2]$. The preceding proof permits

$$C(K,f)=b^{N}\prod_{i}C_{i},\qquad N=qn.$$

Indeed, the top index is $\leq b^{\dim_{\mathbb{R}}V_{\infty}}\leq b^{N}$, and the exact conditional density on $W$ contributes no class-dependent factor. The compact set of unipotent representatives used to establish that identity may vary with $M_{*}$. Only the resulting identity is used here.

Finally put $m_{i}=[E_{i}:\mathbb{Q}]$, $N=\sum_{i}m_{i}e_{i}$ and $k_{F}=\sum_{i}m_{i}\ell_{i}$. The unipotent and norm-one factors have absolute determinant one on every ideal. Hence

$$d_{\xi}=\prod_{i}s_{i}^{m_{i}e_{i}/N}\in[1,2],\qquad\frac{h_{F}(g\widehat{\xi})}{h_{F}(g)}=|\det_{\mathbb{R}}(\widehat{\xi}|F_{\infty})|=\prod_{i}(s_{i}/d_{\xi})^{m_{i}\ell_{i}}\in[2^{-k_{F}},2^{k_{F}}].$$

This proves the asserted simultaneous bounds since $k_{F}\leq N$. ∎

### 4.2. Short vectors and vectors near a kernel

###### Lemma 4.2 (Nondivergence and kernel avoidance).

Fix a regular compact matrix set $\mathcal{C}$, $\gamma>0$, and $R_{0}>0$. In $P^{f}_{T,c}$ restrict to $Y=X/T\in\mathcal{C}$ and $h_{F}\geq T^{\gamma}$ for every proper nonzero ideal. Denote integration on this restricted measure by $\int_{*}$. Uniformly for $0<R,\tau\leq 1$ and $1\leq r<n$,

$$\displaystyle\int_{*}\#\{0\neq w\in L:\|w\|<R\} \displaystyle\ll R^{N}+T^{-\gamma},$$

$$\displaystyle\int_{*}\#\{0\neq w\in L:\|w\|<R_{0},\ \|Y_{v}^{r}w_{v}\|<\tau\ \text{for every }v\} \displaystyle\ll_{R_{0}}\tau^{q(n-r)}+T^{-\gamma}.$$

Constants can depend on $K,f,\mathcal{C},c,\gamma$.

###### Proof.

Unfold by integral conjugacy classes and fix $X_{*}$ on $M_{*}$. Denote its quotient measure on $G/\Gamma_{X_{*}}$ by $d\omega$. Set $Y(g)=gX_{*}g^{-1}/T$ and let $\mathcal{A}_{H}$ impose $Y(g)\in\mathcal{C}$ and $h_{F}(g)\geq H$ for all proper nonzero ideals. The normalized multiplier $\widehat{\xi}$ of Lemma 4.1 centralizes $\Gamma_{X_{*}}$, so right translation by $\widehat{\xi}$ preserves $d\omega$. For either vector region $\mathcal{V}(Y)$ in the statement,

$$\displaystyle Y(g\widehat{\xi}) \displaystyle=Y(g), \displaystyle g\widehat{\xi}\in\mathcal{A}_{H} \displaystyle\Longrightarrow\ g\in\mathcal{A}_{2^{-N}H},$$

$$\displaystyle g\widehat{\xi}w\in\mathcal{V}(Y) \displaystyle\Longrightarrow\ g\xi w=d_{\xi}g\widehat{\xi}w\in 2\mathcal{V}(Y) \displaystyle(1\leq d_{\xi}\leq 2).$$

Change variables and average these inequalities to obtain

$$\int_{\mathcal{A}_{H}}\sum_{0\neq w\in M_{*}}\mathbf{1}_{\mathcal{V}(Y)}(gw)\,d\omega\leq\int_{\mathcal{A}_{2^{-N}H}}\mathbb{E}_{\xi}\sum_{0\neq w\in M_{*}}\mathbf{1}_{2\mathcal{V}(Y)}(g\xi w)\,d\omega.$$

Partition the right-hand sum by $F=Aw$ and take $H=T^{\gamma}$. For $F=A$ its volume factor is $O(R^{N})$ in the ball case. In the tube case write the local singular values of $Y_{v}^{r}$ in decreasing order. Every limit of contributing matrices in $\mathcal{C}$ as $T\to\infty$ is regular nilpotent, so $\sigma_{n-r}(Y_{v}^{r})\geq c_{\mathcal{C}}>0$ on the contributing support for all large $T$. In right singular coordinates $u$ this gives

$$\|Y_{v}^{r}u\|^{2}=\sum_{j}\sigma_{j}^{2}|u_{j}|^{2}<4\tau^{2}\ \Longrightarrow\ |u_{j}|\leq 2\tau/c_{\mathcal{C}}\quad(1\leq j\leq n-r).$$

The other coordinates are bounded by $2R_{0}$, giving total volume $O_{R_{0},\mathcal{C}}(\prod_{v}\tau^{q_{v}(n-r)})=O_{R_{0},\mathcal{C}}(\tau^{q(n-r)})$.

To see the uniformity in the sum over classes, let $W_{\mathfrak{a}}(H^{\prime})$ denote the unmarked quotient mass on $\mathcal{A}_{H^{\prime}}$ for the class $\mathfrak{a}$. For a fixed $g$ in the relaxed region put $\mathcal{V}_{F}=\vol_{gF_{\infty}}(2\mathcal{V}(Y)\cap gF_{\infty})$. The ideals are

$$F=\prod_{i}\epsilon_{i}^{k_{i}}E_{i}[\epsilon_{i}]/(\epsilon_{i}^{e_{i}}),\qquad 0\leq k_{i}\leq e_{i},\qquad\#\{F\lhd A\}=\prod_{i}(e_{i}+1).$$

Lemma 4.1 gives the same bound on every class,

$$C(K,f)\sum_{0<F\leq A}\frac{\mathcal{V}_{F}}{h_{F}(g)}\ \ll\ \mathcal{V}_{A}+T^{-\gamma}.$$

Here $h_{A}$ is fixed, and all proper slices have bounded volume since they lie in a fixed ball in dimension at most $N$. Put $v_{\mathcal{V}}=R^{N}$ for the ball or $v_{\mathcal{V}}=\tau^{q(n-r)}$ for the tube, so that $\mathcal{V}_{A}\ll v_{\mathcal{V}}$. For a continuous regular outer test $B_{0}\geq\mathbf{1}_{\mathcal{C}}$ we obtain, by nonnegativity and unfolding,

$$\displaystyle\int_{*}\#\{0\neq w\in L:w\in\mathcal{V}(Y)\} \displaystyle\ll(v_{\mathcal{V}}+T^{-\gamma})\,S(T)^{-1}\sum_{\mathfrak{a}}W_{\mathfrak{a}}(2^{-N}T^{\gamma})$$

$$\displaystyle\leq C(v_{\mathcal{V}}+T^{-\gamma})P^{f}_{T,c}(B_{0})\ll v_{\mathcal{V}}+T^{-\gamma}.$$

In the second line $2^{-N}T^{\gamma}\geq c$ for large $T$, and Proposition 3.7 bounds the last unmarked mass. This sums the classes before taking a limit in $T$. ∎

###### Lemma 4.3 (Tightness and kernel avoidance on regular support).

For every nonnegative $B\in C_{c}$ of regular compact support, the measures $B(Y)P^{f}_{T,c}$ have uniformly bounded mass and are tight as $T\to\infty$. Each subsequential weak limit is supported over $\mathcal{N}^{\rm reg}\times P$ and satisfies

$$(L\setminus\{0\})\cap\prod_{v}\ker Y_{v}^{n-1}=\varnothing\quad\text{almost everywhere}.$$

###### Proof.

Proposition 3.7 bounds the masses. Corollary 2.2 confines the height coordinates to a fixed compact neighborhood of $P$; every matrix limit is nilpotent and lies on the regular support. Discarding $h_{F}<T^{\gamma}$ for a proper ideal costs $O_{B}(\gamma+1/\log T)$ by (2.1) and the wall-strip bound. Existence of a lattice vector in a strict ball and a strict tube defines an open condition. Markov’s inequality, the strip estimate and Lemma 4.2 give, for each $\gamma>0$,

$$\displaystyle\limsup_{T\to\infty}P^{f}_{T,c}(\text{some }0<\|w\|<R) \displaystyle\ll C_{1}\gamma+C_{\gamma}R^{N},$$

$$\displaystyle\limsup_{T\to\infty}P^{f}_{T,c}(\text{some }0<\|w\|<R_{0},\ \max_{v}\|Y_{v}^{\,n-1}w_{v}\|<\tau) \displaystyle\ll C_{1}\gamma+C_{\gamma,R_{0}}\tau^{q}.$$

Both estimates are for the weighted measure $B(Y)P^{f}_{T,c}$. Portmanteau passes them to any weak limit on regular support. For each fixed $R_{0}$, first let $\tau\downarrow 0$ at fixed $\gamma$, then let $\gamma\downarrow 0$. The tube probability in the limit is zero for that $R_{0}$. Taking the countable union over $R_{0}=1,2,\ldots$ gives (4.3). For tightness the first display gives

$$\lim_{R\downarrow 0}\limsup_{T\to\infty}P^{f}_{T,c}(\exists\,w\in L:\ 0<\|w\|<R)\leq C_{1}\gamma\qquad(\gamma>0)$$

on the fixed regular test. Now let $\gamma\downarrow 0$ and apply Mahler’s criterion.

The real Mahler criterion applies here as follows. In a fixed integral basis of $\mathcal{O}_{K}^{n}$ let $g_{j}B_{j}$ be convergent real frames with $g_{j}\in G$ and $B_{j}\in\GL_{N}(\mathbb{Z})$. For each generator $a$ of $\mathcal{O}_{K}$ the matrices $B_{j}^{-1}aB_{j}=(g_{j}B_{j})^{-1}a(g_{j}B_{j})$ are integral and bounded. On a subsequence they are constant for all generators. Then $B_{j}B_{j_{0}}^{-1}$ is integral, invertible and $\mathcal{O}_{K}$-linear. This gives convergent representatives modulo $\Gamma$ and proves the required properness.

∎

### 4.3. Unipotent invariance and the determinant

Put $K_{\infty}^{1}=\{z\in K_{\infty}^{\times}:\prod_{v}|z_{v}|^{q_{v}}=1\}$, $G^{\prime}=\prod_{v}\SL_{n}(K_{v})$, and define

$$\mathcal{T}_{\det}=K_{\infty}^{1}/\mathcal{O}^{\times},\qquad\delta(g\Gamma)=[(\det g_{v})_{v}],\qquad\mathcal{X}_{d}=\delta^{-1}(d).$$

The compact group $\mathcal{T}_{\det}$ has probability Haar measure. Write $m_{d}$ for the $G^{\prime}$-invariant probability on the translated fiber $\mathcal{X}_{d}$. For $Y\in\mathcal{N}^{\rm reg}$ set

$$U_{Y}=\prod_{v}\left\{\exp\!\left(\sum_{j=1}^{n-1}t_{v,j}Y_{v}^{j}\right):t_{v,j}\in K_{v}\right\},\qquad K(Y)=\prod_{v}\ker(Y_{v}^{n-1}).$$

The unit theorem gives compactness of $\mathcal{T}_{\det}$. The fiber over the identity is $G^{\prime}/\SL_{n}(\mathcal{O})$, since $\det\Gamma=\mathcal{O}^{\times}$; translation identifies the other fibers with it.

###### Lemma 4.4 (Unipotent invariance of the conditional measure).

Let $\nu$ be a subsequential limit as in Lemma 4.3. Disintegrate it over $(Y,x,d)$, $d=\delta(L)$. For almost every base point its conditional lattice probability satisfies

$$u_{*}\nu_{Y,x,d}=\nu_{Y,x,d}\qquad(u\in U_{Y}).$$

###### Proof.

Fix an infinite place $v$, $1\leq j<n$, $t\in K_{v}$, and a class representative $X_{*}$. Put, at $v$,

$$Z_{j,T}=(X_{*,v}/T)^{j}-\frac{\operatorname{tr}((X_{*,v}/T)^{j})}{n}I_{n},\qquad u_{j,T}(t)=\exp(tZ_{j,T}),$$

and put $u_{j,T}(t)=1$ elsewhere. This translates the unfolded class on the right, preserves Haar measure and has determinant one. Its action on a physical lattice is on the left by $gu_{j,T}(t)g^{-1}$. Each invariant ideal is preserved, and

$$\log\frac{h_{F}(gu_{j,T}(t))}{h_{F}(g)}=q_{v}\operatorname{Re}\big(t\,\operatorname{tr}(Z_{j,T}|F_{v})\big)=O_{t,K,f}(T^{-j}).$$

The traces involve only the fixed eigenvalues with multiplicities. In physical coordinates the local flow is $\exp(t[(gX_{*}g^{-1}/T)_{v}^{j}-\operatorname{tr}((X_{*,v}/T)^{j})I_{n}/n])$. The trace depends only on $f$. Thus convergence to $\exp(tY_{v}^{j})$ along $gX_{*}g^{-1}/T\to Y$ is uniform on fixed compact matrix sets, simultaneously in the integral class.

The prefix trace calculation also gives

$$\|x_{T}(gu_{j,T}(t))-x_{T}(g)\|_{\infty}\ll_{t,K,f}T^{-j}/\log T.$$

A cutoff crossing has $h_{F}/c=\exp(O(T^{-j}))$. By (2.1) it lies within $O(1/\log T)$ of $x(I)+Q(b(I))=0$, whose mass is $o(1)$ by the rough strip bound. The translations fix $Y$, the determinant coset $d$, and hence $B(Y)$. On the compact height range from Corollary 2.2, the height displacement tends to zero uniformly.

For $\Phi\in C_{c}$ of $(L,Y,x,d)$, change variables in the unfolded integral and omit the cutoff crossings. Uniform convergence of the physical flows and the height displacement gives

$$\int(\Phi\circ\Theta_{v,j,t}-\Phi)\,d\nu=0,\qquad\Theta_{v,j,t}(L,Y,x,d)=(\exp(tY_{v}^{j})L,Y,x,d).$$

Since $\Theta_{v,j,t}$ fixes the base $(Y,x,d)$, disintegration gives

$$(\exp(tY_{v}^{j}))_{*}\nu_{Y,x,d}=\nu_{Y,x,d}$$

for almost every base point, simultaneously on a countable dense set of $t$. Continuity extends the equality to all $t\in K_{v}$. The local powers generate $U_{Y}$, proving the assertion. ∎

###### Lemma 4.5 (Haar measure on a determinant fiber).

Let $Y\in\mathcal{N}^{\rm reg}$, $d\in\mathcal{T}_{\det}$, and let $\nu$ be a probability on $\mathcal{X}_{d}$. Then

$$\left.\begin{aligned} u_{*}\nu&=\nu&&(u\in U_{Y}),\\ \nu\{L:(L\setminus\{0\})\cap K(Y)\neq\varnothing\}&=0\end{aligned}\right\}\quad\Longrightarrow\quad\nu=m_{d}.$$

###### Proof.

*The algebraic group attached to an ergodic component.*  Ratner’s measure theorem [16] gives an ergodic component as invariant probability $m$ on $HL_{*}\simeq H/\Delta$, with $U_{Y}\subset H\subseteq G^{\prime}$ and $\Delta=\operatorname{Stab}_{H}(L_{*})$ a lattice. We may use connected $H$. Indeed $U_{Y}\subset H^{\circ}$, and the $H^{\circ}$-orbits in $H/\Delta$ are disjoint open invariant sets. Full support and ergodicity leave only one. Replace $H$ by $H^{\circ}$ and $\Delta$ by its intersection with $H^{\circ}$.

Use the rational frame of $L_{*}$ and set $\mathbf{S}=\overline{\Delta}^{\,\rm Zar}$ in the restriction of scalars of $\SL_{n}$. The elements of $\Delta$ are rational in this frame, so $\mathbf{S}$ is defined over $\mathbb{Q}$. By Chevalley’s stabilizer-of-a-line theorem [14, Theorem 4.27], there is an algebraic representation and a projective point $[v]$ with stabilizer $\mathbf{S}$. Consider the equivariant map

$$\Phi:H/\Delta\longrightarrow\mathbb{P}(V),\qquad h\Delta\longmapsto h[v].$$

Its image law $\lambda=\Phi_{*}m$ is $U_{Y}$-invariant and ergodic. Take a real one-parameter generator with nilpotent derivative $\mathsf{N}$. For a nonzero $w$ let $j=\max\{i:\mathsf{N}^{i}w\neq 0\}$. Then

$$[\exp(t\mathsf{N})w]=\left[\sum_{i=0}^{j}\frac{t^{i}}{i!}\mathsf{N}^{i}w\right]\longrightarrow[\mathsf{N}^{j}w]\qquad(t\to+\infty).$$

For $\lambda$-almost every $[w]$, Poincaré recurrence for the time-one map supplies integers $m_{k}\to\infty$ with

$$[w]=\lim_{k}[\exp(m_{k}\mathsf{N})w]=[\mathsf{N}^{j}w].$$

If $j>0$, then $\mathsf{N}^{j}w=cw$ for some $c\neq 0$ implies $0=\mathsf{N}^{j+1}w=c\mathsf{N}w$, contradicting $\mathsf{N}^{j}w\neq 0$. Thus $j=0$ and $\mathsf{N}w=0$. Intersect the full-measure sets for the finitely many generators. The action of $U_{Y}$ on that intersection is trivial. Ergodicity of $\lambda$ forces $\lambda=\delta_{[w_{0}]}$. Full support of $m$ and continuity of $\Phi$ then give

$$\Phi(h\Delta)=\Phi(\Delta)=[v]\quad(h\in H),\qquad\Delta\subset H\subset\mathbf{S}(\mathbb{R}),\qquad\overline{H}^{\,\rm Zar}=\overline{\Delta}^{\,\rm Zar}.$$

Recurrence gives fixed projective points. Ergodicity is the additional step that makes the entire image a single point.

*A reducible projection gives a forbidden vector.*  In the rational structure given by $L_{*}$, let $\mathbf{H}_{\sigma}$ be the projection of $\mathbf{S}_{\mathbb{C}}$ to the factor for an embedding $\sigma:K\hookrightarrow\mathbb{C}$. Suppose it preserves an $r$-plane, $0<r<n$. Its fixed-plane locus satisfies

$$\varnothing\neq\operatorname{Gr}(r,n)^{\mathbf{H}_{\sigma}}\subseteq\operatorname{Gr}(r,n)^{\exp(\mathbb{C}Y_{\sigma})}=\{\ker Y_{\sigma}^{r}\}$$

in the corresponding frame. Indeed the Jordan module is $\mathbb{C}[t]/(t^{n})$, whose unique submodule of dimension $r$ is $(t^{\,n-r})=\ker t^{r}$. The projected group is defined over $\sigma(K)$: the stabilizer of $\sigma$ in $\operatorname{Aut}(\mathbb{C}/\mathbb{Q})$ preserves this projection of the rational group $\mathbf{S}$. In Plücker coordinates $[p_{I}]$ for the unique invariant plane, choose $p_{I_{0}}\neq 0$. Uniqueness gives

$$\tau(p_{I}/p_{I_{0}})=p_{I}/p_{I_{0}}\quad(\tau\in\operatorname{Aut}(\mathbb{C}/\sigma(K))),\qquad p_{I}/p_{I_{0}}\in\sigma(K).$$

On the affine chart $p_{I_{0}}\neq 0$, these ratios include the signed entries of the row-reduced matrix of the plane. This constructs the descended $K$-plane explicitly. At every other embedding the conjugate plane is fixed by the corresponding projected group and consequently equals the local Jordan plane in physical coordinates. If $V$ denotes the descended plane, choose $0\neq w\in V\cap L_{*}$ by clearing denominators. Since $H$ preserves all these planes,

$$hw\in(hL_{*}\setminus\{0\})\cap\prod_{v}\ker Y_{v}^{r}\subseteq(hL_{*}\setminus\{0\})\cap K(Y)\qquad(h\in H).$$

Thus every point of this orbit has a forbidden vector, contradicting the almost-everywhere avoidance on the component.

*Irreducible projections generate the whole group.*  The Zariski closure of the connected group $H$ is geometrically connected: $H$ lies in the identity component of its complex closure and is Zariski dense there. Thus each projected algebraic group is connected. In the remaining case its Lie algebra $\mathfrak{h}$ acts irreducibly on $\mathbb{C}^{n}$, since the stabilizer of a subspace is closed and contains the connected group whenever its Lie algebra contains $\mathfrak{h}$. Let $R_{u}$ be the unipotent radical of this projected group. Its fixed subspace $V^{R_{u}}$ is nonzero by triangularization. Normality and irreducibility give

$$0\neq V^{R_{u}}\subseteq\mathbb{C}^{n}\text{ invariant}\ \Longrightarrow\ V^{R_{u}}=\mathbb{C}^{n}\ \Longrightarrow\ R_{u}=\{1\}.$$

Schur’s lemma places the connected center in the scalar subgroup of $\SL_{n}$, which is finite. Its Lie algebra is therefore zero and $\mathfrak{h}$ is semisimple. Choose an $\mathfrak{sl}_{2}$-triple $(Y,H,F)$ in $\mathfrak{h}$ by Jacobson–Morozov. The regular Jordan block makes $\mathbb{C}^{n}$ the irreducible module of dimension $n$. Clebsch–Gordan gives

$$\mathfrak{sl}_{n}(\mathbb{C})\simeq\bigoplus_{j=1}^{n-1}\operatorname{Sym}^{2j}(\mathbb{C}^{2}),\qquad[Y,Y^{j}]=0,\qquad[H,Y^{j}]=2jY^{j}.$$

The one-parameter groups defining $U_{Y}$ give $Y^{j}\in\mathfrak{h}$ for $1\leq j<n$. Each $Y^{j}\neq 0$ is the highest-weight vector of the unique summand of weight $2j$. In particular

$$\mathfrak{h}\supseteq\bigoplus_{j=1}^{n-1}\operatorname{span}_{\mathbb{C}}\{(\operatorname{ad}F)^{b}Y^{j}:0\leq b\leq 2j\},\qquad\dim\mathfrak{h}\geq\sum_{j=1}^{n-1}(2j+1)=n^{2}-1.$$

Thus every projection is $\mathfrak{sl}_{n}(\mathbb{C})$.

It remains to exclude relations between projections. Write $\mathfrak{s}=\operatorname{Lie}\mathbf{S}_{\mathbb{C}}\subseteq\bigoplus_{\sigma}\mathfrak{g}_{\sigma}$, $\mathfrak{g}_{\sigma}=\mathfrak{sl}_{n}(\mathbb{C})$, and $\mathfrak{i}_{\sigma}=\mathfrak{s}\cap\mathfrak{g}_{\sigma}$. The independent local flows give a nonzero element supported on the factor of each real embedding. At a complex place the real flow derivatives complexify to $a=(Y,\bar{Y})$ and $b=(iY,-i\bar{Y})$; $(a-ib)/2=(Y,0)$ and $(a+ib)/2=(0,\bar{Y})$. Thus $\mathfrak{i}_{\sigma}\neq 0$ for every embedding. For $z\in\mathfrak{g}_{\sigma}$ choose $\tilde{z}\in\mathfrak{s}$ projecting to $z$. Then

$$[z,w]=[\tilde{z},w]\in\mathfrak{i}_{\sigma}\quad(w\in\mathfrak{i}_{\sigma})\quad\Longrightarrow\quad\mathfrak{i}_{\sigma}=\mathfrak{g}_{\sigma}\quad\Longrightarrow\quad\mathfrak{s}=\bigoplus_{\sigma}\mathfrak{g}_{\sigma},$$

by simplicity. Consequently $H$ is real Zariski dense in $G^{\prime}$. The stabilizer of the real subspace $\operatorname{Lie}H$ in the adjoint representation is Zariski closed and contains $H$. It therefore contains $G^{\prime}$, so $\operatorname{Lie}H$ is an ideal. The independent local flow derivatives give a nonzero intersection with each simple real factor. Hence $\operatorname{Lie}H=\operatorname{Lie}G^{\prime}$ and, by connectedness, $H=G^{\prime}$. Every ergodic component satisfying avoidance is therefore $m_{d}$; the hypothesis gives avoidance on almost every component. ∎

### 4.4. The determinant marginal

###### Lemma 4.6 (The ambient lattice on regular support).

Let $B\in C_{c}$ have regular compact support and satisfy the reflection condition of Theorem 1.1. For bounded continuous $\psi$ and $\rho\in C_{c}(\mathcal{X})$,

$$\lim_{T\to\infty}P^{f}_{T,c}\big(\rho(L)\psi(x_{T})B(Y)\big)=\mu(\rho)A_{0}\eta_{n}(B)\int_{P}\psi(x)\,dx.$$

###### Proof.

By linearity take $B,\psi\geq 0$. Lemmas 4.3, 4.4, and 4.5 give $\nu_{Y,x,d}=m_{d}$ for any subsequential limit of $BP^{f}_{T,c}$. It remains to determine the $d$-marginal of $\psi(x)d\nu$.

For $z\in K_{\infty}^{1}$, multiplication of the lattice by $zI_{n}$ preserves the matrix and all ideal covolumes:

$$\delta(zL)=[z^{n}]\delta(L),\qquad\frac{h_{F}(zL,X)}{h_{F}(L,X)}=\prod_{v}|z_{v}|^{q_{v}\dim_{K}F}=1.$$

It preserves $P^{f}_{T,c}$ by Haar invariance. Thus the weighted determinant marginal $\omega_{\psi}$ of $\nu$ is invariant under $\mathcal{T}_{\det}^{n}$. Local $n$th roots show

$$\mathcal{T}_{\det}/\mathcal{T}_{\det}^{n}\simeq\begin{cases}\{1\},&n\text{ odd},\\ \{\pm 1\}^{r_{1}}/\operatorname{sgn}(\mathcal{O}^{\times}),&n\text{ even}.\end{cases}$$

For even $n$, a class in the kernel of the sign quotient can be multiplied by a unit to become positive at all real places, after which it has local $n$th roots. Their total norm modulus is one. For odd $n$ the roots exist at every place.

Whenever the sign quotient is nontrivial, each required reflection $R_{v}$ preserves $B$, the prefix heights and the measure, while multiplying $d$ by the corresponding sign. Therefore $\omega_{\psi}$ is invariant under all of $\mathcal{T}_{\det}$, and

$$\omega_{\psi}=\nu(\psi)m_{\mathcal{T}_{\det}},\qquad\nu(\rho\psi)=\int_{\mathcal{T}_{\det}}m_{d}(\rho)\,d\omega_{\psi}(d)=\nu(\psi)\int_{\mathcal{T}_{\det}}m_{d}(\rho)\,dm_{\mathcal{T}_{\det}}(d)=\nu(\psi)\mu(\rho).$$

Proposition 3.7 gives $\nu(\psi)=A_{0}\eta_{n}(B)\int_{P}\psi\,dx$. Every subsequence has the same limit for this test, which proves the assertion. ∎

###### Example (An angular test that fails at the free lattice).

Take $K=\mathbb{Q}(\sqrt{3})$, $s=\sqrt{3}$, $f(t)=t^{2}-st+1$, and let $v_{+},v_{-}$ be its two real places. We claim

$$(X_{v_{+}})_{21}(X_{v_{-}})_{21}>0\qquad\bigl(X\in M_{2}(\mathcal{O}_{K}),\ \chi_{X}=f\bigr).$$

Indeed, if $\alpha$ is a root and $F=K(\alpha)$, then $\alpha=(s+i)/2$ can be taken to be a primitive twelfth root of unity. The basis $1,\alpha$ has relative discriminant $s^{2}-4=-1$, a unit, so $\mathcal{O}_{K}[\alpha]=\mathcal{O}_{F}$. The signature of $F$ is $(0,2)$, and $|\Delta_{F}|=|\Delta_{K}|^{2}=144$. Minkowski’s ideal-class bound is

$$\left(\frac{4}{\pi}\right)^{2}\frac{4!}{4^{4}}\sqrt{144}=\frac{18}{\pi^{2}}<2.$$

Every ideal class therefore has an integral representative of norm one. Under $K^{2}\simeq F$ an $X$-stable free lattice becomes a fractional $\mathcal{O}_{F}$-ideal. It is principal, and the basis obtained by multiplying $1,\alpha$ by its generator shows that every such $X$ is $hCh^{-1}$, where

$$C=\begin{pmatrix}0&-1\\ 1&s\end{pmatrix},\qquad h\in\GL_{2}(\mathcal{O}_{K}).$$

At either real place $v$ write $h_{v}^{-1}e_{1}=(u,w)^{t}$. Then

$$(X_{v})_{21}=\det(e_{1},X_{v}e_{1})=\det(h_{v})\bigl(u^{2}+s_{v}uw+w^{2}\bigr)=\det(h_{v})\bigl((u+s_{v}w/2)^{2}+w^{2}/4\bigr).$$

The quadratic factor is positive. Every unit of $\mathbb{Z}[\sqrt{3}]$ has norm $+1$, since $a^{2}-3b^{2}=-1$ is impossible modulo $3$. Thus the determinants of $h$ at the two places have the same sign, proving the claim.

The open set $\{Y:(Y_{v_{+}})_{21}(Y_{v_{-}})_{21}<0\}$ contains the nilpotent pair $(E_{21},-E_{21})$, where $E_{21}$ is the matrix unit. Choose $0\leq B\in C_{c}$ supported in this set with $B(E_{21},-E_{21})>0$. The map $(k,U)\mapsto kUk^{-1}$ takes some point to each indicated matrix, so the inverse image of a small neighborhood on which $B>0$ contains a nonempty open set of positive product measure. Hence

$$\eta_{2}(B)>0,\qquad\sum_{\chi_{X}=f,\ X\in M_{2}(\mathcal{O}_{K})}B(X/T)=0\qquad(T>0).$$

For this $K,f$, Theorem 1.1 fails for the displayed angular test. The entry box satisfies the required reflection symmetry.

### 4.5. Localization and removal of the singular set

###### Proposition 4.7 (The cyclic count at a single lattice).

Let $\psi,B$ satisfy the test conditions of Theorem 1.1, and let $A_{0}$ be the constant of Proposition 3.7. Then

$$\lim_{T\to\infty}\frac{1}{S(T)}\sum_{\begin{subarray}{c}X\in M_{n}(\mathcal{O})\\ \min_{X}=\chi_{X}=f\end{subarray}}\psi(x_{T}(X))B(X/T)=A_{0}\,\eta_{n}(B)\int_{P}\psi(x)\,dx.$$

The formula also holds for $B=\mathbf{1}_{\Omega}$ when $\Omega$ is bounded Borel, $\eta_{n}(\partial\Omega)=0$, and the applicable reflection condition holds.

###### Proof.

For $n=1$ the fiber contains the single matrix prescribed by $f$, $x_{T}=0$, and $Y\to 0$. Assume $n\geq 2$. Write $M_{T}(\psi,B)$ for the normalized sum in the statement and $M_{T}(B)=M_{T}(1,B)$.

Begin with $\psi,B\geq 0$. For regular compact support, Lemma 4.6 supplies the joint limit with an arbitrary compactly supported lattice test. We use it to localize at $L_{\rm std}$, then control the singular part.

*Specializing to the free lattice.*  Choose a relatively compact identity neighborhood $\mathcal{U}\subset G$ mapping injectively to $\mathcal{X}$, symmetric under inversion and conjugation by every required reflection. Let $\rho\geq 0$ be a continuous bump on its image, $\mu(\rho)=1$. Exterior powers of a frame and its inverse are uniformly bounded on the patch. The integral exterior lattice is discrete in every rank, hence every nonzero primitive submodule has covolume bounded below there. Choose $c$ below this bound. For $h\in\mathcal{U}$ conjugation is then a bijection from the cyclic matrices on $L_{\rm std}=\mathcal{O}^{n}$ to those on $hL_{\rm std}$, all passing the cuts. Set

$$B^{-}_{\mathcal{U}}(Z)=\inf_{h\in\overline{\mathcal{U}}}B(hZh^{-1}),\qquad B^{+}_{\mathcal{U}}(Z)=\sup_{h\in\overline{\mathcal{U}}}B(hZh^{-1}).$$

For a small patch these envelopes are continuous on a common regular compact support and have the required symmetries. On that support all contributing $x_{T}$ lie in a fixed compact set $K_{0}$, enlarged slightly if necessary. In fact on the patch

$$|\log H_{j}(hL_{\rm std})-\log H_{j}(L_{\rm std})|\leq C_{\mathcal{U}},\qquad\|x_{T}(hL_{\rm std},hXh^{-1})-x_{T}(L_{\rm std},X)\|_{\infty}\leq 2C_{\mathcal{U}}/\log T,$$

where $H_{j}$ refers to the corresponding conjugate prefix. With $\omega_{\psi,K_{0}}$ the modulus of continuity there, set $\epsilon_{T}=\omega_{\psi,K_{0}}(2C_{\mathcal{U}}/\log T)$. The two envelope inequalities and $\mu(\rho)=1$ give

$$P^{f}_{T,c}(\rho\psi B^{-}_{\mathcal{U}})-e_{T}\leq M_{T}(\psi,B)\leq P^{f}_{T,c}(\rho\psi B^{+}_{\mathcal{U}})+e_{T},\qquad 0\leq e_{T}=\epsilon_{T}P^{f}_{T,c}(\rho B^{+}_{\mathcal{U}})=o(1).$$

The unweighted regular limit bounds the last integral. First let $T\to\infty$ and then shrink the patch. The envelopes converge uniformly to $B$, so the regular-support assertion follows for every bounded continuous weight.

*Controlling the singular part at finite height.*  Write $\Sigma_{u}=\{Y:\min_{v}\|Y_{v}^{\,n-1}\|_{\mathrm{F}}\leq u\}$. On a fixed identity patch conjugation enlarges the box and $u$ by bounded factors. For a prefix of $K$-dimension $r_{j}$, put $k=qr_{j}$ and $N=qn$. Choose $N-k$ independent rows $a_{i}$ of the integral matrix representing $g_{j}(X)$ before changing the frame. Its saturated kernel has primitive normal wedge obtained by dividing $a_{1}\wedge\cdots\wedge a_{N-k}$ by the gcd of its minors. With uniform metric distortion,

$$1\ll H_{j}\ll\|a_{1}\wedge\cdots\wedge a_{N-k}\|\ll_{M}(1+T)^{r_{j}(N-k)}.$$

Thus even on singular support $x_{T}$ lies in a fixed bounded range $\Omega_{1}$. Bound the patch bump by its supremum and drop the ideal cuts while retaining $\Omega_{1}$.

We now track the change of the power $Z^{n-1}$ in the rough domination of Lemma 3.6. At one place in an adapted orthonormal frame write $B_{j}=Z_{jj}$, $C_{jl}=Z_{jl}$. The eigenvalues of $B_{j}$ are the fixed layer eigenvalues divided by $T$. On a bounded ball the characteristic equation gives, uniformly in the frame,

$$B_{j}^{b_{j}}=-\sum_{a=1}^{b_{j}}c_{ja}(T)B_{j}^{b_{j}-a},\qquad|c_{ja}(T)|\ll_{K,f}T^{-a},\qquad\|B_{j}^{b_{j}}\|_{\mathrm{F}}\ll_{M,K,f}T^{-1}.$$

In expanding $Z^{n-1}$, a word visiting distinct blocks $i_{1}<\cdots<i_{p}$ and avoiding every $B_{j}^{b_{j}}$ has length at most $(p-1)+\sum_{a\leq p}(b_{i_{a}}-1)=\sum_{a\leq p}b_{i_{a}}-1$. Equality at $n-1$ forces the word

$$B_{1}^{b_{1}-1}C_{12}B_{2}^{b_{2}-1}\cdots C_{\ell-1,\ell}B_{\ell}^{b_{\ell}-1}$$

at entry $1,\ell$, also valid for $\ell=1$. Every other term is $O_{M}(T^{-1})$ for fixed $K,f$. Put $s_{*}=\prod_{e\in\mathcal{E}}s_{e}$. Scaling the exceptional blocks by $1/2\leq s_{e}\leq 2$ gives

$$\|(\mathcal{R}_{s}Z)^{n-1}-s_{*}Z^{n-1}\|_{\mathrm{F}}\ll_{M,K,f}T^{-1}.$$

For example, $Z=T^{-1}\left(\begin{smallmatrix}1&T\\ 0&1\end{smallmatrix}\right)$ with $f=(t-1)^{2}$ gives $\mathcal{R}_{s}Z-sZ=(1-s)I_{2}/T$; exact homogeneity already fails in this two-dimensional fiber.

In the proof of the rough domination use the actual flag frame for each smoothed block. Its diagonal spectra remain prescribed throughout. By (4.4) every image of a contributing original matrix lies in a fixed enlarged ball and in $\Sigma_{C(u+T^{-1})}$. For each fixed $u>0$ and sufficiently large $T$ one may therefore use the closed set $\{\|Y\|\leq M^{\prime}\}\cap\Sigma_{C^{\prime}u}$ as the outer test in that proof. Formula (3.2), bounded $|\Omega_{1}|$, and the upper bound for a compact closed set under vague convergence give

$$\limsup_{T\to\infty}M_{T}(\mathbf{1}_{\{H_{\Box}\leq M\}\cap\Sigma_{u}})\ll_{M,K,f}\eta_{n}(\{\|Y\|\leq M^{\prime}\}\cap\Sigma_{C^{\prime}u}).$$

To evaluate the last bound, write $Y_{v}=kUk^{-1}$ in the angular integral. Then $\|Y_{v}^{n-1}\|_{\mathrm{F}}=\prod_{a<n}|U_{a,a+1}|$. Bound every upper entry by $R\geq 1$. With $q_{v}=[K_{v}:\mathbb{R}]$, radial coordinates $z_{a}=(|U_{a,a+1}|/R)^{q_{v}}$ on these disks give constant times $dz_{a}$. For $p=n-1$, the substitution $z_{j}=e^{-t_{j}}$ yields, for $0<a\leq 1$,

$$\vol\{z\in[0,1]^{p}:\textstyle\prod_{j}z_{j}\leq a\}=\frac{1}{(p-1)!}\int_{\log(1/a)}^{\infty}e^{-t}t^{p-1}\,dt=a\sum_{j=0}^{p-1}\frac{(\log(1/a))^{j}}{j!}.$$

Take $a=(C^{\prime}u/R^{p})^{q_{v}}$, enlarging $R$ if necessary. The other angular entries are bounded. Summing over the offending places gives

$$\limsup_{T\to\infty}M_{T}(\mathbf{1}_{\{H_{\Box}\leq M\}\cap\Sigma_{u}})\ll_{M,K,f}\sum_{v\mid\infty}u^{q_{v}}(1+|\log u|)^{n-2}\qquad(0<u\leq 1/2).$$

The constant is independent of $u$; $u$ is fixed before taking the upper limit in $T$.

*Removing the cutoff.*  Let $\chi_{u}(Y)\in[0,1]$ be continuous in $\min_{v}\|Y_{v}^{n-1}\|_{\mathrm{F}}$, zero up to $u$ and one from $2u$ onwards. Its product with $B$ has regular compact support and preserves the required reflections. For $\operatorname{supp}B\subseteq\{H_{\Box}\leq M\}$,

$$|M_{T}(\psi,B)-M_{T}(\psi,\chi_{u}B)|\leq\|\psi\|_{\infty}\|B\|_{\infty}M_{T}(\mathbf{1}_{\{H_{\Box}\leq M\}\cap\Sigma_{2u}}).$$

Use the regular-support formula, (4.5), and the same angular bound for $\eta_{n}$, then let $u\downarrow 0$. Positive and negative parts give the assertion for signed tests. Finally let $\Omega$ be bounded with $\eta_{n}(\partial\Omega)=0$. For $\varepsilon>0$ regularity supplies compactly supported continuous functions $0\leq B_{-}\leq\mathbf{1}_{\Omega}\leq B_{+}\leq 1$ with $\eta_{n}(B_{+}-B_{-})<\varepsilon$. When Theorem 1.1 requires symmetry, average both envelopes over the finite group of real-place reflections. Invariance of $\Omega$ preserves the inequalities and invariance of $\eta_{n}$ preserves the error. In particular

$$\limsup_{T\to\infty}|M_{T}(\psi,\mathbf{1}_{\Omega})-M_{T}(\psi,B_{-})|\leq\|\psi\|_{\infty}A_{0}\vol(P)\eta_{n}(B_{+}-B_{-})<\|\psi\|_{\infty}A_{0}\vol(P)\varepsilon.$$

The limiting angular integrals obey the same estimate. Let $\varepsilon\downarrow 0$. ∎

To identify $A_{0}$, apply Proposition 4.7 to $g$ and the product of local Frobenius balls with $\psi=1$. Every matrix on this squarefree fiber is cyclic. Cai–Deng’s coefficient gives $A_{0}\vol(Z)\prod_{v}\kappa_{q_{v}D}=C^{\mathrm{F}}_{K,g}$, so $A_{0}=a_{K,g}$. This proves Theorem 1.1 before any estimate for noncyclic matrices is used.

###### Example (The mixed-sign proportion for $t^{2}+1$).

Keep $K=\mathbb{Q}(\sqrt{3})$, $s=\sqrt{3}$, $F=K(i)$, $\alpha=(s+i)/2$, and the real places $v_{+},v_{-}$. For $f=t^{2}+1$ the mixed-sign proportion is

$$\lim_{T\to\infty}\frac{\#\{X\in\mathcal{X}_{f}(\mathcal{O}_{K}):H_{\Box}(X)\leq T,\ (X_{v_{+}})_{21}(X_{v_{-}})_{21}<0\}}{N_{f}^{\Box}(T)}=\frac{3}{10}.$$

*The ten normalized lattices.*  Put $O=\mathcal{O}_{F}=\mathcal{O}_{K}[\alpha]$ and $R=\mathcal{O}_{K}[i]=\mathcal{O}_{K}+2O$. The preceding example proves $h_{F}=1$, and $\sqrt{12}/2<2$ gives $h_{K}=1$. Integral conjugacy classes correspond to full fractional $R$-ideals modulo $F^{\times}$. Every such ideal is free over $\mathcal{O}_{K}$, and

$$OI=O\quad\Longrightarrow\quad 2O\subseteq I\subseteq O,\qquad I\sim I^{\prime}\ \Longleftrightarrow\ I^{\prime}=uI\quad(u\in O^{\times})$$

for normalized ideals. Let $\pi=1+\sqrt{3}$, $\mathfrak{p}=(\pi)$, and $\mathcal{O}_{2}=\mathcal{O}_{K}/\mathfrak{p}^{2}$. Then

$$N\pi=-2,\quad\pi^{2}=2(2+\sqrt{3}),\quad(2)=\mathfrak{p}^{2},\quad\mathcal{O}_{K}/\mathfrak{p}=\mathbb{F}_{2},\quad O/\mathfrak{p}O=\mathbb{F}_{4}.$$

Thus $I/2O\subset O/2O\simeq\mathcal{O}_{2}^{2}$ must contain a primitive vector. Such a vector is a unit modulo $2O$, so this condition is equivalent to $OI=O$. Every preimage is $R$-stable. The elementary divisors and their counts are

$$\begin{array}[]{c|c|c|c}j&\text{elementary divisors of }I\subset O&\text{choice of }I/2O&a_{j}\\ \hline\cr 0&(1,1)&\mathcal{O}_{2}^{2}&1\\ 1&(1,\mathfrak{p})&\text{preimage of a line in }\mathbb{F}_{2}^{2}&(2^{2}-1)/(2-1)=3\\ 2&(1,\mathfrak{p}^{2})&\text{free rank-one summand of }\mathcal{O}_{2}^{2}&(4^{2}-2^{2})/2=6\end{array}$$

*The sign is determined by $j$.*  In the basis $1,\alpha$, multiplication by $i$ is $M=2C-sI_{2}$, where $C=\left(\begin{smallmatrix}0&-1\\ 1&s\end{smallmatrix}\right)$. If the columns of $h$ form an $\mathcal{O}_{K}$-basis of $I$, then

$$X_{I}=h^{-1}Mh,\qquad\det h=\epsilon\pi^{j},\quad\epsilon\in\mathcal{O}_{K}^{\times}.$$

For $z=(u,w)^{t}\neq 0$ at either real place,

$$\det(z,M_{v}z)=2\big((u+s_{v}w/2)^{2}+w^{2}/4\big)>0.$$

Using $z=h_{v}e_{1}$ and $N\epsilon=1$ therefore gives

$$\operatorname{sgn}\big((X_{I,v_{+}})_{21}(X_{I,v_{-}})_{21}\big)=\operatorname{sgn}N(\det h)=(-1)^{j}.$$

This holds throughout the integral conjugacy class.

*Orbit weights and localization.*  Set $U_{I}=\{u\in O^{\times}:uI=I\}$ and $w_{I}=[O^{\times}:U_{I}]$. Write $P_{T}^{[I]}$ for the class contribution to the averaged measure. Since $\ell=1$, unfolding and the finite covering $G/U_{I}\to G/O^{\times}$ give

$$P_{T}^{[I]}(B)=w_{I}P_{T}^{[O]}(B),\qquad\sum_{\begin{subarray}{c}[I]\\ \text{index level }j\end{subarray}}w_{I}=a_{j},\qquad\sum_{[I]}w_{I}=10.$$

Here an archimedean change of basis identifies the orbital integrals, and $w_{I}$ is also the size of the $O^{\times}$-orbit of a normalized lattice.

For a reflection-invariant regular test $B$, the same identity gives the class marginal $w_{I}A_{0}\eta_{2}(B)/10$. Centralizer translations, scalars and reflections preserve the integral $R$-module class. Its short-vector and singular-set errors are bounded by the corresponding total positive errors. Lemmas 4.4–4.6 and the class-preserving identity patch in Proposition 4.7 give

$$\displaystyle\lim_{T\to\infty}P_{T}^{[I]}(\rho B) \displaystyle=\frac{w_{I}}{10}\mu(\rho)A_{0}\eta_{2}(B),$$

$$\displaystyle\lim_{T\to\infty}\frac{N_{[I]}^{\Box}(T)}{N_{f}^{\Box}(T)} \displaystyle=\frac{w_{I}}{10},$$

$$\displaystyle\lim_{T\to\infty}\frac{N_{\rm mixed}^{\Box}(T)}{N_{f}^{\Box}(T)} \displaystyle=\frac{\sum_{[I]:\,j=1}w_{I}}{\sum_{[I]}w_{I}}=\frac{3}{1+3+6}.$$

The second line uses the singular-set bound and the null boundary of the entry box. The sign condition enters through the class calculation.

For comparison, a real reflection exchanges the two sign sets and preserves the box under $\eta_{2}$. Their common boundary is null, since $(k(uE_{12})k^{-1})_{21}=0$ only for $u=0$ or $ke_{1}\parallel e_{1}$. Thus the angular measure assigns proportion $1/2$ to mixed signs.

## 5. Rational conjugacy types and the unrestricted count

The cyclic calculation counts the top rational type. We now bound the other types. The new issue is that two successive layers for the same irreducible polynomial can have different multiplicities. Their intertwiner is then a rectangular matrix over a field.

### 5.1. A mean estimate for a Gaussian on rectangular matrices

Let $E$ be a number field, write $m=[E:\mathbb{Q}]$, and put $H_{a}=\{h\in\GL_{a}(E_{\infty}):|N\det h|=1\}$.

###### Lemma 5.1 (Full-column-rank mean).

Let $1\leq b\leq a$, and let $I$ be a full lattice in $M_{a,b}(E)$. Suppose $\Delta\subset H_{a}$ preserves $I$ under left multiplication and is commensurable with $\GL_{a}(\mathcal{O}_{E})$ in the chosen coordinates. Give $H_{a}/\Delta$ invariant probability. For every positive definite real quadratic form $Q_{0}$ on $M_{a,b}(E_{\infty})$,

$$\int_{H_{a}/\Delta}\ \sum_{\begin{subarray}{c}z\in I\\ \operatorname{rank}_{E}z=b\end{subarray}}e^{-Q_{0}(hz)}\,dh\ \leq C(E,I,\Delta)\int_{M_{a,b}(E_{\infty})}e^{-Q_{0}(X)}\,dX.$$

The constant is independent of the eccentricity and scale of $Q_{0}$.

###### Proof.

Put $\Gamma_{a}=\GL_{a}(\mathcal{O}_{E})$ and choose an integer $d\geq 1$ with $dI\subseteq M_{a,b}(\mathcal{O}_{E})$. Pass to the common finite cover $H_{a}/(\Delta\cap\Gamma_{a})$, always using probability. The pointwise inclusion gives

$$\sum_{\begin{subarray}{c}z\in I\\ \operatorname{rank}z=b\end{subarray}}e^{-Q_{0}(hz)}\leq\sum_{\begin{subarray}{c}z\in M_{a,b}(\mathcal{O}_{E})\\ \operatorname{rank}z=b\end{subarray}}e^{-Q_{0}(hz/d)}.$$

The right-hand sum descends to $H_{a}/\Gamma_{a}$, and

$$\int_{M_{a,b}(E_{\infty})}e^{-Q_{0}(X/d)}\,dX=d^{mab}\int_{M_{a,b}(E_{\infty})}e^{-Q_{0}(X)}\,dX.$$

It suffices to prove the assertion for the standard model.

*The case $b<a$.*  Let $\mathbb{A}_{E}$ be the adeles and $\mathcal{X}_{a}=\GL_{a}(\mathbb{A}_{E})^{1}/\GL_{a}(E)$ with its probability measure. For $b<a$ the independent-column formula [1, (1.5)], [13, Theorem 1.2] is

$$\int_{\mathcal{X}_{a}}\sum_{\begin{subarray}{c}z\in M_{a,b}(E)\\ \operatorname{rank}_{E}z=b\end{subarray}}\Phi(hz)\,dh=\int_{M_{a,b}(\mathbb{A}_{E})}\Phi(X)\,dX,$$

with adelic additive measure normalized by $\vol(\mathbb{A}_{E}/E)=1$. Take $\Phi=e^{-Q_{0}}\mathbf{1}_{M_{a,b}(\widehat{\mathcal{O}}_{E})}$ as an archimedean times finite test. Write $p_{0}>0$ for the mass of the component represented by $H_{a}\times\GL_{a}(\widehat{\mathcal{O}}_{E})$. On it the finite test selects the integral columns and the conditional archimedean probability is the required lattice probability. Since $\Phi\geq 0$, the standard lattice mean $\mathcal{M}(Q_{0})$ satisfies

$$p_{0}\mathcal{M}(Q_{0})\leq\int_{M_{a,b}(\mathbb{A}_{E})}\Phi\,dX=c_{E,a,b}\int_{M_{a,b}(E_{\infty})}e^{-Q_{0}(X)}\,dX.$$

Both constants are independent of the shape of $Q_{0}$.

*The case $b=a$.*  Two nonsingular integral square matrices lie in the same left $\GL_{a}(\mathcal{O}_{E})$-orbit precisely when they have the same row lattice. Its ordered rows are a basis of that lattice, so the stabilizer is trivial. For a representative $z$, the index of its row lattice is $t=|N\det z|$. Right translation on $H_{a}$ shows that the unfolded orbital integral has the form

$$F(t)=\int_{H_{a}}e^{-Q_{0}(t^{1/(am)}h)}\,dh.$$

Indeed $t^{-1/(am)}z\in H_{a}$. The function $F$ is decreasing since $Q_{0}(t^{1/(am)}h)=t^{2/(am)}Q_{0}(h)$.

The number $A(y)$ of such row lattices of index at most $y$ is $O_{E,a}(y^{a})$. To see this, majorize by all full-index submodules; successive coordinate-ideal projection gives their index series $\prod_{j=0}^{a-1}\zeta_{E}(s-j)$. Equivalently at each finite prime this is the triangular-basis calculation over the local discrete valuation ring. Writing $c(m)$ for the coefficients of the first $a-1$ factors, ideal counting bounds the last convolution by

$$A(y)\leq\sum_{m\leq y}c(m)\sum_{N\mathfrak{a}\leq y/m}(N\mathfrak{a})^{a-1}\ll y^{a}\sum_{m\geq 1}\frac{c(m)}{m^{a}}=y^{a}\,O_{E,a}\!\left(\prod_{j=0}^{a-2}\zeta_{E}(a-j)\right).$$

The empty product for $a=1$ is one. Write $r(u)=\sup\{t>0:F(t)>u\}$, with $\sup\varnothing=0$. Integrating superlevel sets gives

$$\int F(t)\,dA(t)\leq\int_{0}^{\infty}A(r(u))\,du\ll\int_{0}^{\infty}r(u)^{a}\,du=a\int_{0}^{\infty}F(t)t^{a-1}\,dt.$$

Haar measure on $\GL_{a}(E_{\infty})$ is a constant times $dh\,dt/t$ in these coordinates. Lebesgue measure on its matrix entries is $t^{a}$ times this Haar measure up to a fixed normalization, since left multiplication has real determinant $|N\det|^{a}$. The singular matrices have entry measure zero. The last integral is thus a fixed multiple of the Gaussian entry integral for every $Q_{0}$. This proves the square case. ∎

### 5.2. The bound for a rational type

For $X\in\mathcal{X}_{f}(\mathcal{O})$ put $K_{i,0}=0,\ K_{i,j}=\ker_{K}p_{i}(X)^{j}$ and

$$\displaystyle r_{ij} \displaystyle=\frac{\dim_{K}K_{i,j}-\dim_{K}K_{i,j-1}}{d_{i}}, \displaystyle s \displaystyle=\#\{(i,j):j\geq 1,\ r_{ij}>0\}.$$

The type is $\operatorname{type}(X)=(r_{ij})_{1\leq i\leq k,\,j\geq 1}$, and its counting function is

$$N_{\boldsymbol{r}}(T)=\#\{X\in\mathcal{X}_{f}(\mathcal{O}):\operatorname{type}(X)=\boldsymbol{r},\ H_{\Box}(X)\leq T\}.$$

Equivalently, if the $p_{i}$-primary part decomposes as $\bigoplus_{a}K[t]/p_{i}^{\lambda_{ia}}$, then

$$r_{ij}=\#\{a:\lambda_{ia}\geq j\},\qquad r_{i1}\geq r_{i2}\geq\cdots,\qquad\sum_{j\geq 1}r_{ij}=e_{i}.$$

###### Lemma 5.2 (The centralizer dimension of a rational type).

For a matrix of type $\boldsymbol{r}$,

$$\dim_{K}\End_{K[t]}(K^{n})=\sum_{i,j}d_{i}r_{ij}^{2},\qquad\dim(\GL_{n}\cdot X)=n^{2}-\sum_{i,j}d_{i}r_{ij}^{2}.$$

###### Proof.

Different primaries have no nonzero intertwiners by Bézout’s identity. Within one primary, an intertwiner is determined by the image of $1$, so

$$\Hom_{K[t]}(K[t]/p_{i}^{a},K[t]/p_{i}^{b})\simeq\{z\in K[t]/p_{i}^{b}:p_{i}^{a}z=0\},\qquad\dim_{K}\Hom=d_{i}\min(a,b).$$

For $M_{i}=\bigoplus_{h}K[t]/p_{i}^{\lambda_{ih}}$, sum the dimensions:

$$\dim_{K}\End_{K[t]}M_{i}=d_{i}\sum_{h,k}\min(\lambda_{ih},\lambda_{ik})=d_{i}\sum_{j\geq 1}\left(\sum_{h}\mathbf{1}_{\lambda_{ih}\geq j}\right)^{2}=d_{i}\sum_{j}r_{ij}^{2}.$$

The invertible centralizers form a nonempty Zariski-open subset of the endomorphism algebra, with the same dimension. The orbit–stabilizer dimension formula gives the second assertion. ∎

###### Proposition 5.3 (Counting a fixed rational type).

Fix $K,f$. For the type with column lengths $r_{ij}$ and $s$ nonzero columns in total,

$$N_{\boldsymbol{r}}(T)\ll_{K,f}T^{q(n^{2}-\sum_{i,j}d_{i}r_{ij}^{2})/2}(\log(2T))^{s-1}.$$

###### Proof.

*The canonical filtration.*  Order the primaries as in Section 2. If $V_{i}=\ker p_{i}(X)^{e_{i}}$, the successive terms of the canonical filtration are

$$F_{i,j}=\Big(\bigoplus_{h<i}V_{h}\Big)\oplus K_{i,j},\qquad F_{i,j}/F_{i,j-1}\simeq E_{i}^{\,r_{ij}},\qquad E_{i}=K[t]/p_{i},$$

where each nonzero layer appears once. The operator on the quotient is multiplication by $t\bmod p_{i}$. Integrate the fixed-lattice count over the identity patch with a probability bump and enlarge the box by its bounded conjugation distortion. For $q_{i,j}(t)=(\prod_{h<i}p_{h}(t)^{e_{h}})p_{i}(t)^{j}$, the kernel-minor estimate of Proposition 4.7 gives

$$F_{i,j}=\ker q_{i,j}(X),\qquad 1\ll h_{F_{i,j}}\ll(1+T)^{C_{K,f}},\qquad|\log h_{F_{i,j}}|\ll\log(2T).$$

Bounding the bump by its supremum and integrating the $s-1$ free heights therefore costs

$$\int_{\text{retained heights}}\prod_{a<s}d\log H_{a}\ll_{K,f}(\log(2T))^{s-1}.$$

For one layer write $R=\mathcal{O}[t]/p_{i}$, $E=K[t]/p_{i}$, $a=r_{ij}$. For each full $R$-lattice $I\subset E^{a}$ and a fixed nonzero integer $d$ with $d\mathcal{O}_{E}\subset R$,

$$d(\mathcal{O}_{E}I)\subseteq I\subseteq\mathcal{O}_{E}I.$$

Up to $\GL_{a}(E)$, the saturations $\mathcal{O}_{E}I$ range over finitely many Steinitz classes, and each quotient $\mathcal{O}_{E}I/d(\mathcal{O}_{E}I)$ is finite. This gives finitely many models and their arithmetic stabilizers are commensurable with $\GL_{a}(\mathcal{O}_{E})$.

*Shears and the remaining full-rank entries.*  Fix a run for $p_{i}$, put $E=K[t]/p_{i}$, and let $s_{i}=\#\{j:r_{ij}>0\}$. Its layers are $V_{j}=E^{m_{j}}$ with $m_{j}=r_{ij}$ and $m_{1}\geq\cdots\geq m_{s_{i}}$. The positive real scale on layer $j$ is still $a_{j}$ from (2.4). If $K_{j}=\ker p_{i}(X)^{j}$ in this primary, then

$$p_{i}(X):K_{j+1}/K_{j}\hookrightarrow K_{j}/K_{j-1},\qquad\operatorname{rank}_{E}z_{j}=m_{j+1},$$

where $p_{i}^{\prime}(A_{j})z_{j}$ is the induced map after identifying the semisimple layers. Conversely, on a filtration $0=W_{0}\subset\cdots\subset W_{k}$ let $N=p_{i}(X)$ lower layers and write $\overline{N}_{h}:\operatorname{gr}_{h}W\to\operatorname{gr}_{h-1}W$ for the adjacent injections. For $h>j$,

$$\operatorname{gr}_{h}(N^{j})=\overline{N}_{h-j+1}\cdots\overline{N}_{h}\text{ is injective},\qquad w\in W_{h}\setminus W_{h-1}\ \Longrightarrow\ N^{j}w\neq 0.$$

Since $N^{j}W_{j}=0$, this proves $\ker N^{j}=W_{j}$ and identifies the canonical filtration uniquely. At distance $h\geq 2$ the projected offset map has components $L_{h}(v)_{j}=v_{j}z_{j+h-1}-z_{j}v_{j+1}$. Injectivity gives an $E$-linear left inverse $\ell_{k}:V_{k}\to V_{k+1}$, $\ell_{k}z_{k}=1$, for each $z_{k}$. Given $y_{j}:V_{j+h}\to V_{j}$, set the last source variable to zero and solve from right to left:

$$v_{j}=(y_{j}+z_{j}v_{j+1})\ell_{j+h-1}\quad\Longrightarrow\quad v_{j}z_{j+h-1}-z_{j}v_{j+1}=y_{j}.$$

This is a right inverse on vector spaces, hence also after extension to the archimedean factors. The left inverses need no integrality. Separately, composition by an integral intertwiner preserves the projected periods, as in Lemma 3.2. Thus $L_{h}$ descends to a surjection of the period tori and pushes probability Haar to probability Haar. Descending induction in $h$ leaves just the full-rank conditions on adjacent blocks.

*Integration along a sequence of equal factors.*  In an orthonormal flag frame let $X_{jl,v}$ be the physical blocks. On $H_{\Box}(X)\leq T$ one has $\|X_{v}\|_{\mathrm{F}}\leq nT$ and $\sum_{j,l}\|X_{jl,v}\|_{\mathrm{F}}^{2}=\|X_{v}\|_{\mathrm{F}}^{2}$. Consequently

$$\mathbf{1}_{H_{\Box}(X)\leq T}\leq e^{n^{2}|S_{\infty}|}\prod_{j,v}\mathbf{1}_{\{\|X_{jj,v}\|_{\mathrm{F}}\leq nT\}}\,\prod_{j<l}\exp\!\left(-T^{-2}\sum_{v}\|X_{jl,v}\|_{\mathrm{F}}^{2}\right).$$

The diagonal cutoffs will bound the orbital integrals after the upper blocks have been integrated. Fix the right centralizer and both orbital coordinates of one adjacent equal-primary edge. In the untransformed block the test is $e^{-Q(z+w)}$ for a positive definite form $Q$, where $w\in W$ and $z$ is the intertwiner. In compatible Lebesgue coordinates, complete the square:

$$\displaystyle Q(z+w) \displaystyle=z^{t}Q_{V}z+2z^{t}Q_{VW}w+w^{t}Q_{W}w,$$

$$\displaystyle Q_{0}(z) \displaystyle=z^{t}(Q_{V}-Q_{VW}Q_{W}^{-1}Q_{VW}^{t})z>0\quad(z\neq 0),$$

$$\displaystyle Q(z+w) \displaystyle=Q_{0}(z)+(w+Q_{W}^{-1}Q_{VW}^{t}z)^{t}Q_{W}(w+Q_{W}^{-1}Q_{VW}^{t}z).$$

With $w_{0}=\dim_{\mathbb{R}}W$, integration gives

$$\int_{W}e^{-Q(z+w)}\,dw=c(Q,W)e^{-Q_{0}(z)},\qquad c(Q,W)=\pi^{w_{0}/2}(\det Q_{W})^{-1/2}.$$

When $W=0$, take $Q_{0}=Q$ and $c(Q,W)=1$. The left centralizer $H_{m_{j}}$ on an edge $j,j+1$ acts on $V=M_{m_{j},m_{j+1}}(E_{\infty})$ by $z\mapsto hz$. Each $h\in H_{m_{j}}$ preserves $W$ and has real determinant of modulus one on $V$ and on the entire block, hence on $W$. Changing $w$ absorbs its action on $W$. Let $I$ be the projected lattice, $\Delta$ its left arithmetic centralizer, $a=m_{j}$ and $b=m_{j+1}$. Writing $h_{W}=\covol(\Lambda\cap W)$, the edge integral is bounded by

$$\displaystyle\frac{c(Q,W)}{h_{W}}\int_{H_{a}/\Delta}\sum_{\begin{subarray}{c}z\in I\\ \operatorname{rank}_{E}z=b\end{subarray}}e^{-Q_{0}(hz)}\,dh \displaystyle\leq\frac{C(E,I,\Delta)c(Q,W)}{h_{W}}\int_{V}e^{-Q_{0}(z)}\,dz$$

$$\displaystyle=C(E,I,\Delta)\covol(I)\int_{V\oplus W}e^{-Q(C^{\prime})}\frac{dC^{\prime}}{\covol\Lambda}.$$

The inequality is Lemma 5.1; $\covol\Lambda=h_{W}\covol I$ gives the equality. The projected lattice is stable under $\Delta$, commensurable in an $E$-basis with $\GL_{a}(\mathcal{O}_{E})$. For $b<a$ the lemma uses the independent-column mean, and for $b=a$ it unfolds row lattices. Only the fixed finite models enter the multiplier, even as the right shape and $Q_{0}$ vary.

Integrate first the ordinary blocks, whose determinants remove both centralizer variables. In each run integrate the remaining edges from left to right. At the first edge the left centralizer occurs nowhere else; replacing that edge by ordinary entry measure removes its right centralizer from that edge as well. Induction applies to the next pair. The uniformity in Lemma 5.1 is what permits this order of integration. Indexing all layers in order, let $b_{j}$ be the $K$-dimension of layer $j$, its primary degree times its column multiplicity. The scale factors thus cancel:

$$\underbrace{\prod_{j<l}(a_{j}/a_{l})^{qb_{j}b_{l}}}_{\text{flag modulus}}\,\underbrace{\prod_{j<l}(Ta_{l}/a_{j})^{qb_{j}b_{l}}}_{\text{Gaussian entry integrals}}=T^{q\sum_{j<l}b_{j}b_{l}}.$$

*The exponent.*  A semisimple layer of size $b=da$ contributes orbital volume $O(T^{q(b^{2}-da^{2})/2})$. At a complex place the spectral blocks are scalar and the rectangular entries count twice in real dimension.

At a real place a conjugate pair $\alpha\pm i\beta$ of multiplicity $a$ contributes the symmetric space $\GL_{2a}(\mathbb{R})/\GL_{a}(\mathbb{C})$. Real positive central scalars are in its stabilizer. On the positive determinant component normalize to $\SL_{2a}(\mathbb{R})$ with stabilizer $\{h\in\GL_{a}(\mathbb{C}):|\det_{\mathbb{C}}h|=1\}$; the other component has the same bound. Write the polar parameter as $\operatorname{diag}(t_{1},\ldots,t_{a},-t_{1},\ldots,-t_{a})$ with $t_{1}\geq\cdots\geq t_{a}\geq 0$. Conjugating $J=\left(\begin{smallmatrix}0&-I\\ I&0\end{smallmatrix}\right)$ by its exponential changes the upper right block to $-\operatorname{diag}(e^{2t_{i}})$ and the lower left to $\operatorname{diag}(e^{-2t_{i}})$. Therefore the height cutoff on $\alpha I+\beta J$ gives $e^{2t_{1}}\ll_{\beta}T$, where the enclosing ball is fixed after scaling by $T$.

For clarity, in the polar density bound [6, (3.7)–(3.8)] each positive restricted root $\lambda$ contributes at most $O(e^{m_{\lambda}\lambda(t)})$. The differences of the $2a$ diagonal weights give $t_{i}-t_{j},t_{i}+t_{j}$ twice for $i<j$, and $2t_{i}$ once. Consequently

$$\displaystyle\sum_{\lambda>0}m_{\lambda}\lambda(t) \displaystyle=2\sum_{i<j}\big((t_{i}-t_{j})+(t_{i}+t_{j})\big)+2\sum_{i}t_{i}$$

$$\displaystyle=2\sum_{i=1}^{a}(2a+1-2i)t_{i}.$$

Enlarging the ordered chamber to the enclosing cube gives

$$\int_{\mathrm{height}\leq T}d\mu_{\rm orb}\ll\prod_{i=1}^{a}\int_{0}^{\log(CT)/2}e^{2(2a+1-2i)t}\,dt\ll T^{\sum_{i=1}^{a}(2a+1-2i)}=T^{a^{2}}.$$

For $u$ real roots and $v$ conjugate pairs, the spectral block widths $m_{\nu}$ are $a$ and $2a$, respectively. The real exponent is therefore

$$\sum_{\nu<\mu}m_{\nu}m_{\mu}+va^{2}=\tfrac{1}{2}\!\left(b^{2}-(u+4v)a^{2}\right)+va^{2}=\tfrac{1}{2}(b^{2}-da^{2}),\qquad d=u+2v.$$

At a complex place there are $d$ widths $a$, with two real coordinates per complex entry. This gives the local exponent $q_{v}(b^{2}-da^{2})/2$ at every place.

The entry integrals, the layer volumes and the $s-1$ height integrals now give

$$\displaystyle N_{\boldsymbol{r}}(T) \displaystyle\ll T^{q\sum_{j<k}b_{j}b_{k}}T^{\frac{q}{2}(\sum_{j}b_{j}^{2}-\sum_{i,j}d_{i}r_{ij}^{2})}(\log(2T))^{s-1}$$

$$\displaystyle=T^{\frac{q}{2}(n^{2}-\sum_{i,j}d_{i}r_{ij}^{2})}(\log(2T))^{s-1}.$$

Here $2\sum_{j<k}b_{j}b_{k}+\sum_{j}b_{j}^{2}=(\sum_{j}b_{j})^{2}=n^{2}$. The exponent deficit is

$$qD_{n}-\frac{q}{2}\left(n^{2}-\sum_{i,j}d_{i}r_{ij}^{2}\right)=q\sum_{i,j}d_{i}\binom{r_{ij}}{2}>0$$

for every noncyclic type. ∎

###### Proof of Corollary 1.3.

A noncyclic type has some $r_{ij}\geq 2$ with $e_{i}\geq 2$. Hence

$$qD_{n}-\tfrac{q}{2}\big(n^{2}-\sum_{i,j}d_{i}r_{ij}^{2}\big)=q\sum_{i,j}d_{i}\binom{r_{ij}}{2}\geq q\delta,\qquad s\leq\sum_{i,j}r_{ij}-1=\ell-1.$$

Substitute in (5.1) and sum over the finitely many primary partitions. ∎

###### Proof of Theorem 1.2.

For a fixed separation $g$, Proposition 4.7 with $\psi=1$, together with the negligible noncyclic count, gives

$$\displaystyle\lim_{T\to\infty}\frac{N_{f}^{\Box}(T)}{S(T)} \displaystyle=A_{0}\vol(P)\prod_{v}J_{n,v},$$

$$\displaystyle\lim_{T\to\infty}\frac{N_{g}^{\Box}(T)}{S(T)} \displaystyle=A_{0}\vol(Z)\prod_{v}J_{n,v},$$

$$\displaystyle C^{\mathrm{F}}_{K,g} \displaystyle=A_{0}\vol(Z)\prod_{v}\kappa_{q_{v}D}.$$

The third line evaluates the same squarefree count as [3, Theorem 1.2]. Dividing the first line by the second yields $\vol(P)/\vol(Z)=1/\prod_{i}e_{i}!$ by (2.3). Substitution of $A_{0}$ from the third line gives (1.4). ∎

## 6. Arithmetic normalization

### 6.1. The number-field coefficient

We express the Frobenius coefficient of the separation in the notation of [3, Theorem 1.2]. Put $A_{g}=K[t]/(g)=\prod_{j}E_{j}$, $\alpha=t\bmod g$, and let $r_{2}$ count the complex places of $K$. For an order $R$ in a finite étale $\mathbb{Q}$-algebra, let $R^{\vee}=\Hom_{\mathbb{Z}}(R,\mathbb{Z})$, with $R$-action $(a\lambda)(r)=\lambda(ar)$, and define for $\operatorname{Re}s$ large

$$\zeta_{R}(s)=\sum_{\begin{subarray}{c}M\subset R^{\vee},\ RM\subseteq M\\ [R^{\vee}:M]<\infty\end{subarray}}[R^{\vee}:M]^{-s},$$

where $M$ ranges over additive subgroups. Embed the factors $E_{j}$ in a common splitting field as in [3, Theorem 1.2]. Sum over common cyclic subfields $K\subseteq E\subseteq\bigcap_{j}E_{j}$ unramified at every place, including infinity. With the resulting diagonal $E$-algebra structure on $A_{g}$, put

$$\mathfrak{S}(g)=\sum_{E}\varphi([E:K])\,\delta(E)\lim_{s\to 1}(s-1)^{\ell}\zeta_{\mathcal{O}_{E}[\alpha]}(s).$$

For $v$ finite write $E_{v}=E\otimes_{K}K_{v}$, $A_{v}=A_{g}\otimes_{K}K_{v}$, and use their maximal orders. Set

$$\mathcal{O}_{E_{v}}^{1}=\ker(N_{E_{v}/K_{v}}:\mathcal{O}_{E_{v}}^{\times}\to\mathcal{O}_{K_{v}}^{\times}),\qquad\delta(E)=\prod_{v\nmid\infty}[\mathcal{O}_{E_{v}}^{1}:\mathcal{O}_{E_{v}}^{1}\cap N_{A_{v}/E_{v}}(\mathcal{O}_{A_{v}}^{\times})].$$

In particular $\delta(K)=1$. Use the completion convention

$$\Lambda_{K}(s)=\zeta_{K}(s)\prod_{v\mid\infty}\Gamma_{v}(s),\quad\Gamma_{\mathbb{R}}(s)=\pi^{-s/2}\Gamma(s/2),\quad\Gamma_{\mathbb{C}}(s)=2(2\pi)^{-s}\Gamma(s).$$

###### Proposition 6.1 (The arithmetic coefficient and the global ball).

With the preceding notation, the coefficient for the entry box is

$$C^{\Box}_{K,f}=\frac{2^{r_{2}D}q^{\ell-1}n^{\ell-2}\prod_{i}d_{i}^{e_{i}}}{|\Delta_{K}|^{D}\pi^{nr_{2}}\operatorname*{Res}_{s=1}\Lambda_{K}(s)\prod_{j=2}^{n}\Lambda_{K}(j)}\frac{\prod_{v}J_{n,v}}{\prod_{i}e_{i}!}\,\mathfrak{S}(g).$$

Here $\Delta_{K}$ is the field discriminant. For the single global Euclidean height $H_{\rm eucl}(X)^{2}=\sum_{v}\|X_{v}\|_{\mathrm{F}}^{2}$, the coefficient is

$$C^{\rm eucl}_{K,f}=C^{\Box}_{K,f}\,\frac{\kappa_{qD}}{\prod_{v}J_{n,v}}.$$

###### Proof.

In [3, Theorem 1.2], the separated layer degrees are $b_{j}=d_{i(j)}$, and the flag factor is $q^{\ell-1}n^{\ell-2}\prod_{j}b_{j}$. The local convention $2\,dx\,dy$ per complex upper entry contributes

$$w_{n}=2^{r_{2}D}\prod_{v\mid\infty}\kappa_{q_{v}D}.$$

Substituting these factors and $\mathfrak{S}(g)$ into the squarefree Frobenius coefficient, then applying (1.4), cancels $\prod_{v}\kappa_{q_{v}D}$ and gives (6.1).

In orthogonal or unitary triangular coordinates the sum of the squared Frobenius norms is the ordinary squared norm on $\mathbb{R}^{qD}$. Hence

$$\eta_{n}(\{H_{\rm eucl}\leq 1\})=\kappa_{qD},\qquad\eta_{n}(\{H_{\Box}\leq 1\})=\prod_{v}J_{n,v}.$$

Both boundaries have zero angular mass by radial integration. Proposition 4.7 supplies the cyclic coefficients. Since $H_{\Box}\leq H_{\rm eucl}$, Corollary 1.3 also bounds the noncyclic contribution in the global ball by $o(S(T))$. If $f$ is squarefree every matrix is cyclic, and $n=1$ gives the single prescribed matrix directly. Taking the ratio of the angular masses proves the assertion. ∎

### 6.2. The product over the rational simple orders

###### Proof of Corollary 1.4.

We evaluate the three factors in (3.3): the flag density, the diagonal density, and the volume of the ordered polytope.

*Flag density.*  Over $\mathbb{Z}$ there is a single projective tuple for the degrees $b_{1},\ldots,b_{\ell}$. Give the shape spaces their lattice probabilities, the frames invariant probability, and the shear quotient its invariant probability. For a primitive unoriented rank-$a$ sublattice of a unimodular lattice of rank $m=a+b$, Kim’s mean value formula [12] gives the density

$$\frac{L_{a}L_{b}}{L_{m}}\,H^{m}\,d\log H$$

in the sublattice covolume $H$. Indeed the coefficient is

$$\binom{m}{a}\prod_{i=1}^{a}\frac{\kappa_{m-i+1}\zeta^{*}(i)}{\kappa_{i}\zeta(m-i+1)},\qquad\zeta^{*}(1)=1,\quad\zeta^{*}(i)=\zeta(i)\ (i>1).$$

Substitution of the ball volumes cancels the binomial coefficient and gives the displayed $L$-ratio. Conditional on the height, the normalized lattice and quotient shapes have invariant probabilities by parabolic disintegration. Put $n_{j}=\sum_{a\geq j}b_{a}$. Iterating on the rescaled quotient telescopes:

$$\prod_{j<\ell}\frac{L_{b_{j}}L_{n_{j+1}}}{L_{n_{j}}}=\frac{\prod_{j=1}^{\ell}L_{b_{j}}}{L_{n}}.$$

At each step the logarithmic height changes by a linear combination of earlier ones, with diagonal derivative one. Thus the height Jacobian is one, and the remaining height power is the modulus in (2.4). Every integral Hom lattice in these standard models has covolume one.

*Density on one diagonal layer.*  For a single simple layer of degree $d$, Section 4 identifies its lattice-averaged orbital mass with the count on $\mathbb{Z}^{d}$ in the Frobenius ball. There is no proper ideal cutoff or logarithmic height coordinate in this case. By [3, Theorem 1.1] that count has coefficient $\kappa_{D_{d}}A_{p}/L_{d}$. The trace-dual lattice of the monogenic order is $p^{\prime}(\alpha)^{-1}\mathbb{Z}[\alpha]$, where $\alpha=t\bmod p$, so sublattices stable under the order give the ordinary ideal zeta function. Hence the summed diagonal multiplier of $\eta_{d}$ is $A_{p}/L_{d}$, also in degree one. The flag and diagonal constants together are $(\prod_{i}A_{p_{i}}^{e_{i}})/L_{n}$.

*Volume of the chamber.*  To evaluate $\vol Z$, put $u_{1},\ldots,u_{\ell}$ for the standard coordinate vectors. For $q=1$, the polytope in Section 2 is the sum of segments

$$\sum_{j<k}b_{j}b_{k}[-\tfrac{1}{2},\tfrac{1}{2}](u_{j}-u_{k}).$$

Indeed the minimum of a subset sum on this zonotope is $-b(I)(n-b(I))/2$. For a linear functional with ordered coefficients, successive differences of coefficients express it as a multiple of the total sum plus a nonnegative combination of nested subset sums. Orienting each segment according to that order simultaneously attains the requisite extreme values. This proves equality of the support functions. In the first $\ell-1$ coordinates, a maximal minor of the edge vectors has absolute value one for a spanning tree and zero otherwise, by successively deleting leaves.

For $\ell\geq 2$, summing the maximal minors in the zonotope volume formula and then using the Prüfer code gives

$$\vol Z=\sum_{\mathcal{T}\ {\rm tree}}\prod_{j}b_{j}^{\deg_{\mathcal{T}}(j)}=\Big(\prod_{j}b_{j}\Big)\sum_{(j_{1},\ldots,j_{\ell-2})\in\{1,\ldots,\ell\}^{\ell-2}}\prod_{a=1}^{\ell-2}b_{j_{a}}=\Big(\prod_{j}b_{j}\Big)n^{\ell-2}.$$

Indeed $j$ occurs $\deg_{\mathcal{T}}(j)-1$ times in the code. For $\ell=1$ the last expression is one by $b_{1}=n$. The preceding flag and diagonal calculations identify $A_{0}$ on continuous regular tests. The sharp entry box contains the singular limit $0$ for $n\geq 2$. Apply Proposition 4.7 to its indicator, whose boundary has zero $\eta_{n}$-measure, and use Corollary 1.3 when some $e_{i}>1$. By (2.3),

$$C^{\Box}_{\mathbb{Q},f}=\underbrace{\frac{\prod_{i}A_{p_{i}}^{e_{i}}}{L_{n}}}_{A_{0}}\underbrace{\frac{n^{\ell-2}\prod_{i}d_{i}^{e_{i}}}{\prod_{i}e_{i}!}}_{\vol(P)}\underbrace{J_{n,\mathbb{R}}}_{\eta_{n}(\Box)}.$$

For $n=1$ the same expression is one. ∎

### 6.3. The residue of a rational simple order

For monic irreducible $p\in\mathbb{Z}[t]$ let $F=\mathbb{Q}[t]/p$, $R=\mathbb{Z}[t]/p$ and $O=\mathcal{O}_{F}$. A fractional $R$-ideal $I$ is a full $\mathbb{Z}$-lattice in $F$ stable under $R$. Put

$$I\sim I^{\prime}\ \Longleftrightarrow\ I^{\prime}=zI\ (z\in F^{\times}),\quad(R:I)=\{z\in F:zI\subset R\},\quad U_{I}=\{u\in F^{\times}:uI=I\}.$$

Write $v(I)$ for covolume in a fixed Lebesgue measure on $F_{\infty}$, and $A_{p}=\operatorname*{Res}_{s=1}\zeta_{R}(s)$.

###### Proposition 6.2 (Residue by lattice classes).

For $R=\mathbb{Z}[t]/p$ as above the residue $A_{p}$ is

$$A_{p}=\frac{\operatorname{Res}_{s=1}\zeta_{F}(s)}{h_{F}}\sum_{[I]}[O^{\times}:U_{I}]\frac{v(R)v(O)}{v(I)v((R:I))}.$$

Here $h_{F}$ is the class number of $F$; the sum is over homothety classes of all full fractional $R$-ideals.

###### Proof.

Writing $\theta=t\bmod p$, trace duality for a monogenic order gives $R^{\vee}=p^{\prime}(\theta)^{-1}R$ under the trace pairing. Multiplication by $p^{\prime}(\theta)$ therefore identifies the submodules counted by $\zeta_{R}$ with integral $R$-ideals, preserving indices. For a fixed representative $J$ of an $O$-ideal class and conductor $\mathfrak{f}$, normalize $OI=J$. Then

$$\mathfrak{f}J=(\mathfrak{f}O)I\subset I\subset J,\qquad\#(J/\mathfrak{f}J)<\infty,\qquad\operatorname{Stab}_{F^{\times}}(J)=O^{\times}.$$

This gives a finite set of homothety classes.

In a fixed class define $A_{I}(y)=\#\{J^{\prime}\subset R:J^{\prime}\sim I,\,[R:J^{\prime}]\leq y\}$. Counting the parameters $z$ gives

$$A_{I}(y)=\#\left\{z\in((R:I)\setminus 0)/U_{I}:|Nz|\leq y\,\frac{v(R)}{v(I)}\right\}\sim c_{F}[O^{\times}:U_{I}]\,\frac{v(R)}{v(I)v((R:I))}\,y.$$

Here $J^{\prime}=zI$ and $[R:zI]=|Nz|v(I)/v(R)$. In the fundamental-region calculation of Lemma 3.3, passing from $O^{\times}$ to $U_{I}$ multiplies the region’s volume by $[O^{\times}:U_{I}]$. Applying it to the lattice $(R:I)$ gives the asymptotic. For $R=O$ each class contributes $c_{F}/v(O)$, so

$$c_{F}=\frac{v(O)}{h_{F}}\operatorname{Res}_{s=1}\zeta_{F}(s),\qquad\lim_{s\downarrow 1}(s-1)\zeta_{R}(s)=\lim_{y\to\infty}y^{-1}\sum_{[I]}A_{I}(y).$$

Indeed if $A(y)=\sum_{[I]}A_{I}(y)=ay+o(y)$, then for real $s>1$

$$(s-1)\zeta_{R}(s)=s(s-1)\int_{1}^{\infty}A(y)y^{-s-1}\,dy\longrightarrow a.$$

For the error, split the integral at a fixed $Y$, bound $|A(y)/y-a|$ by its supremum on $y\geq Y$, and let $Y\to\infty$. Meromorphic continuation [22] identifies the limit with the residue. Substituting $c_{F}$ gives (6.2). ∎

###### Example (A nonmaximal order).

For $p=t^{2}+4$ we have $R=\mathbb{Z}[2i]\subset O=\mathbb{Z}[i]$. Normalize $v(O)=1$. After rescaling a fractional ideal by a field element, its $O$-saturation is $O$, since $O$ has class number one. Then $2O\subset I\subset O$, and $I/2O$ generates $O/2O$ as an ideal. It is either the whole space or a line spanned by a unit. The two unit lines are exchanged by $i$. Thus $I=O,R$ represent all classes up to homothety. For $R$ the unit index is two and $(R:R)=R$; for $O$ the unit index is one and $(R:O)=2O$. The respective summands in (6.2), in the order $R,O$, are $1,1/2$. Consequently $A_{p}=3\pi/8$.

One can check the factor $3/2$ directly at the conductor prime. An ideal in Hermite normal form in the basis $1,2i$ has columns $(ck,0)^{t},(cj,c)^{t}$, with $c,k\geq 1$, $0\leq j<k$, $j^{2}+4\equiv 0\bmod k$. Indeed stability of $(a,0)^{t},(b,c)^{t}$ under $(x,y)\mapsto(-4y,x)$ gives $c\mid a,b$ and then this congruence. The index is $c^{2}k$. Write $z=2^{-s}$. The numbers of roots modulo $1,2,4,8$ are $1,1,2,2$, and there is none modulo $16$. As $2$ ramifies in $O$, this gives

$$\frac{\zeta_{R,2}(s)}{\zeta_{O,2}(s)}=\frac{1+z+2z^{2}+2z^{3}}{1+z}=1+2z^{2},\qquad\left.\frac{\zeta_{R,2}(s)}{\zeta_{O,2}(s)}\right|_{s=1}=\frac{3}{2}.$$

At odd primes $R$ and $O$ coincide locally.

### 6.4. Why primes dividing resultants cancel

For a monic squarefree $a\in\mathbb{Z}[t]$, put

$$R_{a,l}=\mathbb{Z}_{l}[t]/a,\qquad\widetilde{R}_{a,l}=\text{its maximal order},\qquad\mathcal{Z}_{l}(a)=\left.\frac{\zeta_{R_{a,l}}(s)}{\zeta_{\widetilde{R}_{a,l}}(s)}\right|_{s=1}.$$

###### Lemma 6.3 (Cancellation of the resultant in the local residue).

If $a,b\in\mathbb{Z}[t]$ are monic, squarefree and coprime over $\mathbb{Q}$, then for every finite prime $l$,

$$\mathcal{Z}_{l}(ab)=\mathcal{Z}_{l}(a)\mathcal{Z}_{l}(b).$$

Consequently, for distinct monic irreducible factors $g=\prod_{i=1}^{k}p_{i}$,

$$\lim_{s\to 1}(s-1)^{k}\zeta_{\mathbb{Z}[t]/g}(s)=\prod_{i=1}^{k}A_{p_{i}}.$$

###### Proof.

Let $\mathrm{OI}_{l}(a)$ be the integral orbital mass, with maximal compact centralizer of volume one. Yun’s identity in the normalization of [3, Theorem 10.1 and its proof] is

$$\mathcal{Z}_{l}(a)=\frac{\mathrm{OI}_{l}(a)}{[\widetilde{R}_{a,l}:R_{a,l}]}.$$

Fix stable intersection and projection lattices $L_{a},L_{b}$ in the two rational summands. Every lift of this pair has the form

$$L(u)=\{(x+uy,y):x\in L_{a},\ y\in L_{b}\},\qquad u\in\Hom_{\mathbb{Q}_{l}}(L_{b}\otimes\mathbb{Q}_{l},L_{a}\otimes\mathbb{Q}_{l}).$$

Two parameters give the same lift exactly when their difference lies in $\Lambda=\Hom_{\mathbb{Z}_{l}}(L_{b},L_{a})$. If $A,B$ are multiplication by $t$, stability means $Au-uB\in\Lambda$. The Sylvester map $S:u\mapsto Au-uB$ is invertible over $\mathbb{Q}_{l}$ and preserves $\Lambda$. Thus the set of lifts is

$$\mathcal{L}=S^{-1}\Lambda/\Lambda,\qquad|\mathcal{L}|=[\Lambda:S\Lambda]=|\det S|_{l}^{-1}=|\operatorname{Res}(a,b)|_{l}^{-1}.$$

For the compact stabilizer $U$ of $(L_{a},L_{b})$ and its stabilizer $U_{x}$ of a lift,

$$\sum_{[x]\in U\backslash\mathcal{L}}\frac{1}{\vol U_{x}}=\frac{1}{\vol U}\sum_{[x]}[U:U_{x}]=\frac{|\operatorname{Res}(a,b)|_{l}^{-1}}{\vol U}.$$

Summing over the base pairs gives $\mathrm{OI}_{l}(ab)=|\operatorname{Res}(a,b)|_{l}^{-1}\mathrm{OI}_{l}(a)\mathrm{OI}_{l}(b)$. The exact sequence

$$0\longrightarrow R_{ab,l}\longrightarrow R_{a,l}\oplus R_{b,l}\xrightarrow{(u,v)\mapsto u-v}\mathbb{Z}_{l}[t]/(a,b)\longrightarrow 0$$

gives the same factor in the order index. Indeed the last module is the cokernel of multiplication by $b$ on $\mathbb{Z}_{l}[t]/a$, whose determinant is $\operatorname{Res}(a,b)$. Since $\widetilde{R}_{ab,l}=\widetilde{R}_{a,l}\oplus\widetilde{R}_{b,l}$,

$$[\widetilde{R}_{ab,l}:R_{ab,l}]=|\operatorname{Res}(a,b)|_{l}^{-1}[\widetilde{R}_{a,l}:R_{a,l}][\widetilde{R}_{b,l}:R_{b,l}].$$

Divide the two identities and apply Yun’s formula. Finally $\zeta_{\mathbb{Z}[t]/g}/\prod_{i}\zeta_{\mathbb{Z}[t]/p_{i}}$ is a finite product of local rational functions, and each has value one at $s=1$. This proves the global residue identity. ∎

For example, let $a=t$, $b=t-p$, with $p$ prime, and set $x=p^{-s}$. In the basis $1,t$, an ideal of $\mathbb{Z}_{p}[t]/(t(t-p))$ has Hermite normal form

$$\left\langle(p^{h+k},0),(p^{h}j,p^{h})\right\rangle,\qquad 0\leq j<p^{k},\quad j(j+p)\equiv 0\bmod p^{k}.$$

The numbers of roots for $k=0,1,2$ are $1,1,p$. For every $k\geq 3$ the number is $2p$. Thus

$$\frac{\zeta_{R_{t(t-p),p}}(s)}{\zeta_{\mathbb{Z}_{p}\times\mathbb{Z}_{p}}(s)}=\frac{1-x}{1+x}\left(1+x+px^{2}+\frac{2px^{3}}{1-x}\right)=1-x+px^{2}.$$

This equals one at $s=1$ and exhibits the dependence on $s$ away from the residue in Lemma 6.3.

## 7. Split quadratic fibers and short eigenlines

Suppose $f=(t-\lambda)(t-\mu)$ with $\lambda,\mu\in\mathcal{O}$. For a cyclic $X$ the primary flag has one proper term after choosing the first eigenvalue. When $\lambda\neq\mu$ either eigenline can occur first; for a nonscalar double root the eigenline is unique. An irreducible quadratic has no $K$-eigenline and is outside this argument. The scalar double-root matrix is counted separately. Put

$$a_{K}=\frac{2^{r_{1}}(2\pi)^{r_{2}}}{\sqrt{|\Delta_{K}|}},\qquad b_{K}=\frac{2^{r_{1}+r_{2}-1}h_{K}R_{K}}{w_{K}\zeta_{K}(2)}\,a_{K}^{2}.$$

Here $r_{1},r_{2},h_{K},R_{K},w_{K}$ have their usual meanings (real places, complex places, class number, regulator and number of roots of unity), with $R_{K}=1$ in unit rank zero.

###### Theorem 7.1 (Split quadratic fibers).

For $\lambda,\mu\in\mathcal{O}$ fixed, $m=\#\{\lambda,\mu\}$,

$$N^{\Box}_{(t-\lambda)(t-\mu)}(T)=mqa_{K}b_{K}\,T^{q}\log T+O_{K,\lambda,\mu}(T^{q}).$$

We count matrices on one labeled line, then subtract the overlap when two labeled lines are short.

### 7.1. Counting on a fixed eigenline

For $X\in M_{2}(K)$, a *labeled eigenline* is a pair $(P,\lambda)$ with $P\in\mathbb{P}^{1}(K)$ and $(X-\lambda I)P=0$. For $P=[u:v]$ define

$$I_{P}=u\mathcal{O}+v\mathcal{O},\qquad M_{w}=\max(|u|_{w},|v|_{w}),\qquad h(P)=\frac{\prod_{w\mid\infty}M_{w}^{q_{w}}}{NI_{P}}.$$

Here $NI_{P}$ is the absolute norm of the fractional ideal represented by $u,v$. Scaling $(u,v)$ by $z\in K^{\times}$ multiplies the numerator and denominator by the same $|N_{K/\mathbb{Q}}z|$. Thus $h$ depends only on $P$. Schanuel’s estimate [18] and partial summation give

$$\#\{P:h(P)\leq x\}=b_{K}x^{2}+O_{K}(x^{2-1/q}\log(2x)),\qquad\sum_{h(P)\leq x}h(P)^{-2}=2b_{K}\log x+O_{K}(1).$$

###### Lemma 7.2 (A labeled eigenline).

For $P\in\mathbb{P}^{1}(K)$, put $h=h(P)$ and define

$$\displaystyle M_{\lambda,\mu}(P,T) \displaystyle=\#\{X\in M_{2}(\mathcal{O}):H_{\Box}(X)\leq T,\ X|_{P}=\lambda,\ X|_{K^{2}/P}=\mu\},$$

$$\displaystyle E(P,T) \displaystyle=M_{\lambda,\mu}(P,T)-a_{K}T^{q}/h^{2}.$$

Here $X|_{K^{2}/P}$ denotes the induced endomorphism. Uniformly for $T\geq 2$, and for each fixed $c\geq 0$,

$$\displaystyle|E(P,T)| \displaystyle\ll_{K,\lambda,\mu}1+(Th^{-2/q})^{q-1}+T^{q-1}h^{-2},$$

$$\displaystyle\sum_{h(P)\leq(T+c)^{q/2}}|E(P,T)| \displaystyle\ll_{K,\lambda,\mu,c}T^{q}.$$

###### Proof.

Choose the representative $I=I_{P}$ from a fixed list of ideal classes and balance the generators by units so that $M_{w}\asymp_{K}h^{1/q}$. Define

$$B_{P}=\binom{u}{v}(-v,u),\qquad zB_{P}\in M_{2}(\mathcal{O})\ \Longleftrightarrow\ zI^{2}\subseteq\mathcal{O}\ \Longleftrightarrow\ z\in I^{-2}.$$

These are exactly the integral maps killing $P$ with image in $P$. An integral splitting of the saturated line gives one lift $X_{0}$; the full set is $X_{0}+I^{-2}B_{P}$. At each place $w$ let $\Pi_{P,w}$ be orthogonal projection onto $P_{w}$. The lift $X_{*,w}=\mu_{w}I_{2}+(\lambda_{w}-\mu_{w})\Pi_{P,w}$ satisfies $\|X_{*,w}\|_{\max}\leq c_{0}$, with $c_{0}$ independent of $P$. Since it has the two prescribed actions, $X_{*,w}=X_{0,w}+\xi_{w}B_{P,w}$ for some $\xi_{w}$. Thus

$$|z-\xi_{w}|M_{w}^{2}-c_{0}\leq\|X_{0,w}+zB_{P,w}\|_{\max}\leq|z-\xi_{w}|M_{w}^{2}+c_{0}.$$

The local parameter region $D_{w}(T)$ therefore satisfies, for $T>c_{0}$,

$$\big\{|z-\xi_{w}|\leq(T-c_{0})/M_{w}^{2}\big\}\ \subseteq D_{w}(T)\ \subseteq\big\{|z-\xi_{w}|\leq(T+c_{0})/M_{w}^{2}\big\}.$$

The centers are permitted to vary with $P$. For the product at the middle radii the volume calculation is

$$\frac{2^{r_{1}}\pi^{r_{2}}T^{q}}{\prod_{w}M_{w}^{2q_{w}}}\cdot\frac{1}{2^{-r_{2}}|\Delta_{K}|^{1/2}(NI)^{-2}}=\frac{a_{K}T^{q}}{h^{2}}.$$

A fixed-thickness boundary layer of a product of intervals and disks of radii $\leq L$ has volume $O_{K}((1+L)^{q-1})$, also if one radius is shortened. A bounded fundamental cell for each of the finitely many lattices $I^{-2}$ thus gives error $O_{K}(1+(Th^{-2/q})^{q-1})$. Changing $T$ to $T\pm c_{0}$ adds $O(T^{q-1}/h^{2})$. The outer bound covers bounded $T$ as well. On dyadic $h\asymp H$, Schanuel’s bound gives $O_{K}(H^{2})$ lines, so the total error is

$$\ll\sum_{\begin{subarray}{c}H=2^{j},\ j\geq 0\\ H\ll(T+c)^{q/2}\end{subarray}}\big(H^{2}+T^{q-1}H^{2/q}+T^{q-1}\big)\ll_{K,\lambda,\mu,c}T^{q}.$$

∎

###### Proof of Theorem 7.1.

*A double root.*  Use $B=(T+c)^{q/2}$, with a fixed $c$ large enough for both eigenvalues. For a nonscalar matrix with double root, $X-\lambda I_{2}=zB_{P}$ with $z\neq 0$; integrality gives $|Nz|(NI)^{2}\geq 1$, whence $h(P)\leq B$. There is a unique eigenline. Summing Lemma 7.2 over $h\leq B$ and omitting the scalar once per line costs $O(T^{q})$; restore the scalar once. The main term is

$$a_{K}T^{q}(2b_{K}\log B+O(1))=qa_{K}b_{K}T^{q}\log T+O(T^{q}).$$

*Two distinct roots.*  For different eigenvalues label their lines $P,Q$. If $p,p^{\prime}$ span them with coordinate ideals $I,J$, write $\mathfrak{d}=(\det(p,p^{\prime}))/(IJ)$. This is integral, and the matrix $X-\mu I_{2}$ is $(\lambda-\mu)$ times the projection onto $P$ along $Q$. Its entry ideal is $(\lambda-\mu)/\mathfrak{d}$. Therefore $1\leq N\mathfrak{d}\leq|N(\lambda-\mu)|$ and, using the maximum entry in the rank-one projection at each place,

$$\prod_{w\mid\infty}\|X-\mu I_{2}\|_{w,\max}^{q_{w}}=\frac{|N(\lambda-\mu)|}{N\mathfrak{d}}\,h(P)h(Q).$$

It follows that $h(P)h(Q)\leq(T+c)^{q}$, so at least one labeled eigenline has height $\leq B$. Each choice of label contributes the same leading term just computed. We must subtract the overlap.

If both heights are at most $B$ and $h(P)=h$, the product on the left is $O(hB)$. At one place the local norm is therefore $O((T+c)(h/B)^{1/q})$. In Lemma 7.2 shorten the radius at that place by the factor $(h/B)^{1/q}$, up to a fixed constant. The uniformly bounded change of origin is absorbed since $h\geq 1$ and $(T+c)B^{-1/q}\geq 1$. The volume contribution per line is $O(T^{q}h^{-2}(h/B)^{1/q})$; the boundary errors still have total $O(T^{q})$. Sum over the finitely many places and over dyadic $h\leq B$. On $2^{-j-1}B<h\leq 2^{-j}B$ there are $O_{K}((2^{-j}B)^{2})$ lines. Summing the shortened volumes and the boundary errors therefore gives

$$N_{\rm overlap}(T)\ll T^{q}\sum_{j\geq 0}2^{-j/q}+O(T^{q})\ll_{K,\lambda,\mu}T^{q}.$$

Inclusion–exclusion now yields the factor $m=2$. ∎

For $n=2$, the largest entry modulus of $kE_{12}k^{-1}$ is $\max(|k_{11}|^{2},1-|k_{11}|^{2})$. The real circle parameter and the complex Haar column give, respectively,

$$J_{2,\mathbb{R}}=\frac{8}{\pi}\int_{0}^{\pi/4}\sec^{2}\theta\,d\theta=\frac{8}{\pi},\qquad J_{2,\mathbb{C}}=\pi\int_{0}^{1}\frac{dx}{\max(x,1-x)^{2}}=2\pi.$$

For $g=t(t-1)$, $\mathcal{O}[t]/g=\mathcal{O}\times\mathcal{O}$, so $\mathfrak{S}(g)=(\operatorname{Res}_{s=1}\zeta_{K}(s))^{2}$. Inserting the angular values in (6.1) for $f=t^{2}$ and using $\operatorname{Res}_{s=1}\zeta_{K}(s)=a_{K}h_{K}R_{K}/w_{K}$ gives $qa_{K}b_{K}$, as above. For $\mathbb{Q}$ the two leading coefficients are $24/\pi^{2}$ and $48/\pi^{2}$; for $\mathbb{Q}(i)$ they are $\pi^{3}/(2\zeta_{\mathbb{Q}(i)}(2))$ and twice this value.

### 7.2. The rational nilpotent cone

###### Proposition 7.3 (An exact count and a secondary term).

Assume $K=\mathbb{Q}$. For every integer $H\geq 0$,

$$N_{t^{2}}^{\Box}(H)=1+8\sum_{m\leq\sqrt{H}}\varphi(m)\lfloor H/m^{2}\rfloor.$$

As $H\to\infty$, the two-term expansion is

$$N_{t^{2}}^{\Box}(H)=\frac{24}{\pi^{2}}H\log H+\left(\frac{4(3\gamma-1)}{\zeta(2)}-\frac{8\zeta^{\prime}(2)}{\zeta(2)^{2}}\right)H+O(H^{2/3}).$$

Here $\gamma$ is Euler’s constant.

###### Proof.

Primitive unoriented pairs of maximum norm $m$ give $4\varphi(m)$ lines, with $\varphi(1)=1$. On each line the nonzero integer parameter takes both signs and has modulus at most $H/m^{2}$. Adding the zero matrix gives (7.1). The secondary term is the matrix version of Elkies’s square-product estimate [4]. We give the calculation. For the connection, a nilpotent matrix is $\left(\begin{smallmatrix}x&b\\ c&-x\end{smallmatrix}\right)$ with $x^{2}=-bc$. Each ordered pair of positive integers $\leq H$ with square product gives four such matrices; the axes give $4H+1$.

For $A(x)=\sum_{b^{2}m\leq x}b$, split at $U=\lfloor x^{1/3}\rfloor$, $V=\lfloor x/U^{2}\rfloor$. With $L_{m}=\lfloor\sqrt{x/m}\rfloor$ the exact decomposition is

$$A(x)=\sum_{b\leq U}b\lfloor x/b^{2}\rfloor+\tfrac{1}{2}\sum_{m\leq V}L_{m}(L_{m}+1)-\tfrac{1}{2}VU(U+1).$$

Since $U,V\asymp x^{1/3}$, summing $b\lfloor x/b^{2}\rfloor=x/b+O(b)$ and $L_{m}(L_{m}+1)=x/m+O(\sqrt{x/m})$ gives

$$\displaystyle A(x) \displaystyle=x(\log U+\gamma)+\tfrac{x}{2}(\log V+\gamma)-\tfrac{x}{2}+O(x/U+U^{2}+x/V+\sqrt{xV}+UV)$$

$$\displaystyle=\tfrac{x}{2}\log x+\tfrac{3\gamma-1}{2}x+O(x^{2/3}).$$

Here $U^{2}V=x+O(U^{2})$. Substituting $\varphi(k)=\sum_{d\mid k}\mu(d)k/d$ into (7.1) now gives

$$\frac{N_{t^{2}}^{\Box}(H)-1}{8}=\sum_{d\leq\sqrt{H}}\mu(d)A(H/d^{2})=\frac{H(\log H+3\gamma-1)}{2\zeta(2)}-\frac{H\zeta^{\prime}(2)}{\zeta(2)^{2}}+O(H^{2/3}).$$

Here $\sum d^{-4/3}<\infty$. Extending the main sums to infinity costs $O(\sqrt{H}\log(2H))$, and differentiating the reciprocal zeta series gives $\sum_{d\geq 1}\mu(d)\log d/d^{2}=\zeta^{\prime}(2)/\zeta(2)^{2}$. ∎

###### Corollary 7.4 (The height of the kernel line).

Let $v_{X}$ be a primitive generator of the kernel of a nonzero integral nilpotent matrix $X$, and set $u_{H}(X)=\log\|v_{X}\|_{2}/\log H-1/2$. For each $s\in\mathbb{R}$,

$$\lim_{H\to\infty}\frac{\#\{0\neq X\in M_{2}(\mathbb{Z}):X^{2}=0,\ H_{\Box}(X)\leq H,\ u_{H}(X)\leq s\}}{N_{t^{2}}^{\Box}(H)-1}=\begin{cases}0,&s\leq-1/2,\\ 2s+1,&-1/2<s<0,\\ 1,&s\geq 0.\end{cases}$$

Thus the limit is the uniform law on $[-1/2,0]$.

###### Proof.

For fixed $0<u\leq 1/2$, restrict the sum in (7.1) to $m\leq H^{u}$. Removing the floors costs $O(H^{2u})$. Writing $m=dk$ in the divisor formula for $\varphi$ gives

$$\sum_{m\leq x}\frac{\varphi(m)}{m^{2}}=\sum_{d\leq x}\frac{\mu(d)}{d^{2}}\sum_{k\leq x/d}\frac{1}{k}=\frac{\log x}{\zeta(2)}+O(1),$$

since $\sum_{d\geq 1}d^{-2}\log(2d)<\infty$. The restricted count is $8uH\log H/\zeta(2)+O(H)$. Its ratio to the total tends to $2u$, the distribution function of the uniform law on $[0,1/2]$. Replacing the maximum coordinate by Euclidean length changes the logarithm by at most $\log\sqrt{2}$. This also directly verifies the orientation of the chamber in Theorem 1.1. ∎

###### Proposition 7.5 (The threshold for an integral translation).

For $c\in\mathbb{Z}$ with $a_{c}=|c|\geq 1$,

$$N_{(t-c)^{2}}^{\Box}(H)=N_{t^{2}}^{\Box}(H)-4a_{c}\quad\bigl(H\geq(a_{c}-1)^{2}+1,\ H\in\mathbb{Z}\bigr).$$

The least integer from which the equality holds at every height is $(a_{c}-1)^{2}+1$. The equality fails at $H=(a_{c}-1)^{2}$ for every $a_{c}\geq 1$.

###### Proof.

For a primitive line $(u,v)$, with $m=\max(|u|,|v|)$, direct inspection gives

$$H_{\Box}(cI_{2}+zB_{P})=\max\{|z|m^{2},\ |c-zuv|,\ |c+zuv|\}=\max\{|z|m^{2},\ a_{c}+|zuv|\}.$$

For $|u|\neq|v|$, loss of a nonzero parameter implies

$$|z|m^{2}\leq H<a_{c}+|z|m(m-1)\ \Longrightarrow\ |z|m\leq a_{c}-1\ \Longrightarrow\ H\leq(a_{c}-1)m\leq(a_{c}-1)^{2}.$$

Above this bound the scalar is present, and only the slopes $1,-1$ lose points. Together they lose $2\cdot 2\#\{j\in\mathbb{Z}:H-a_{c}<j\leq H\}=4a_{c}$ parameters. For sharpness take $a_{c}\geq 3$, $m=a_{c}-1$, $H=m^{2}$, and $(u,v,z)=(m,m-1,1)$. Then $a_{c}+|uv|=m+1+m(m-1)=H+1$, so this third slope also loses a point. For $a_{c}=1,2$ the preceding heights are $0,1$; the trace excludes every translated matrix there, and (7.1) gives $1,9$. ∎

## Appendix A Series for the real and complex box factors

For $n=1$, $J_{1,v}=1$. We give a convergent evaluation with an explicit error bound for $n\geq 2$. Let $d=q_{v}D_{n},\ s=d/2,\ b=n^{2}$. Independently sample $k$ from Haar probability on $\mathcal{K}_{v}$ and $U$ uniformly on the real Euclidean unit sphere of $\mathfrak{n}_{n}(K_{v})$. In row order set $x_{ab}=|(kUk^{-1})_{ab}|^{2}$; denote these $n^{2}$ coordinates by $x_{1},\ldots,x_{b}$. Then $x_{j}\geq 0$ and $\sum_{j}x_{j}=1$. For $m\geq 1$ put

$$P_{m}=\sum_{|\alpha|=m}\binom{m}{\alpha}\left(\frac{m}{\max_{j}\alpha_{j}}\right)^{s}\mathbb{E}(x_{1}^{\alpha_{1}}\cdots x_{b}^{\alpha_{b}}).$$

###### Proposition A.1 (A convergent series for the box factor).

The moments in $P_{m}$ are rational. With $L=sb^{s+1}$,

$$J_{n,v}=\kappa_{d}\left(1+\sum_{h=1}^{\infty}(P_{4^{h}}-P_{4^{h-1}})\right),\qquad|J_{n,v}-\kappa_{d}P_{m}|\leq\kappa_{d}L\sqrt{(1-1/b)/m}.$$

The series converges absolutely.

###### Proof.

*Error bound.*  Put $F(x)=(\max_{j}x_{j})^{-s}$ on the probability simplex. Conditional on $x$, let $M\sim\operatorname{Multinomial}(m,x)$. For a unit direction $U$, the box cuts its radial line at $r=(\max_{j}x_{j})^{-1/2}$. With probability measure on directions the radial density is $d\kappa_{d}\,r^{d-1}dr$, so

$$J_{n,v}=d\kappa_{d}\,\mathbb{E}\int_{0}^{(\max_{j}x_{j})^{-1/2}}r^{d-1}\,dr=\kappa_{d}\mathbb{E}F(x),\qquad P_{m}=\mathbb{E}F(M/m).$$

The second equality is the multinomial mass formula. On the simplex, $\max_{j}x_{j}\geq 1/b$. The mean value theorem gives

$$|F(x)-F(y)|\leq sb^{s+1}|\max_{j}x_{j}-\max_{j}y_{j}|\leq L\|x-y\|_{2}.$$

Therefore

$$\displaystyle\mathbb{E}(\|M/m-x\|_{2}^{2}\mid x) \displaystyle=m^{-1}(1-\sum_{j}x_{j}^{2})\leq(1-1/b)/m,$$

$$\displaystyle|J_{n,v}/\kappa_{d}-P_{m}| \displaystyle\leq L\,\mathbb{E}\|M/m-x\|_{2}\leq L\sqrt{(1-1/b)/m}.$$

Since $P_{1}=1$, the series telescopes, and $|P_{4^{h}}-P_{4^{h-1}}|\leq 3L\sqrt{1-1/b}\,2^{-h}$ proves absolute convergence.

*Rational moments.*  Condition on successive columns of $k$. Let $P$ project orthogonally onto the remaining $a$-dimensional subspace and let $v$ be uniform on its unit sphere. In the complex case only balanced moments survive, and

$$\mathbb{E}\!\left(\prod_{j=1}^{t}v_{i_{j}}\overline{v}_{l_{j}}\right)=\frac{\sum_{\sigma\in S_{t}}\prod_{j=1}^{t}P_{i_{j}l_{\sigma(j)}}}{a(a+1)\cdots(a+t-1)}.$$

In the real case odd moments vanish and

$$\mathbb{E}\prod_{j=1}^{2t}v_{i_{j}}=\frac{\displaystyle\sum_{\mathcal{P}}\prod_{\{u,w\}\in\mathcal{P}}P_{i_{u}i_{w}}}{\displaystyle\prod_{\ell=0}^{t-1}(a+2\ell)},$$

where $\mathcal{P}$ runs over pairings. Both moment identities follow by taking a projected standard Gaussian and factoring off its independent radius. At each step $P=I-\sum_{j}k_{j}k_{j}^{*}$, the sum being over earlier columns. Integrate from the last column back to the first. Treat the real coordinates of the independent triangular $U$ by the real sphere formula with $P=I_{d}$. Expansion of the matrix products gives rational moments: the coefficients lie in $\mathbb{Q}(i)$ and the final expectation is real. This supplies a finite recurrence at each $m$. ∎

## Appendix B An identity at finite height

The affine dependence of the characteristic coefficients on one row or column was used by Habegger, Ostafe and Shparlinski [8, Section 6.1]. We apply that observation in coordinates on the last row. Let $T\geq 0$, $\mathcal{D}_{T}=\{u\in\mathcal{O}:\max_{v\mid\infty}|u|_{v}\leq T\}$, and $A\in\mathcal{D}_{T}^{(n-1)\times n}$. Write $M_{A}(t)=t[I_{n-1}\ \ 0]-A$ and

$$c_{j}(t)=(-1)^{n+j}\det M_{A}(t)_{\widehat{j}}\quad(1\leq j\leq n),$$

where $\widehat{j}$ denotes deletion of column $j$; an empty determinant is one. Choose an integral basis of $\mathcal{O}$. For $u(t)=\sum_{r=0}^{n-1}u_{r}t^{r}$, let $[u]\in\mathbb{Z}^{qn}$ be the concatenation of the integral coordinates of $u_{0},\ldots,u_{n-1}$. The set $\mathcal{D}_{T}$ is finite by discreteness of the Minkowski embedding.

###### Proposition B.1 (Last-row coefficient extraction).

In $qn$ Laurent variables, the entry-box count at every $T\geq 0$ is

$$N_{f}^{\Box}(T)=\sum_{A}[\,\mathbf{z}^{[tc_{n}-f]}\,]\;\prod_{j=1}^{n}\left(\sum_{u\in\mathcal{D}_{T}}\mathbf{z}^{[uc_{j}]}\right).$$

###### Proof.

Laplace expansion along the last row yields

$$\det(tI-X)=\sum_{j}(t\delta_{jn}-u_{j})c_{j}(t)=tc_{n}(t)-\sum_{j}u_{j}c_{j}(t).$$

Since $c_{n}$ is monic of degree $n-1$, $\chi_{X}=f\ \Longleftrightarrow\ \sum_{j}[u_{j}c_{j}]=[tc_{n}-f]$. For each fixed $A$ the product expands as

$$\sum_{(u_{1},\ldots,u_{n})\in\mathcal{D}_{T}^{n}}\mathbf{z}^{\sum_{j}[u_{j}c_{j}]}.$$

Extracting the specified exponent counts its entire fiber with multiplicity one per tuple, including tuples with coincident exponents. Summing over $A$ counts every matrix exactly once. For $K=\mathbb{Q}$, $\mathcal{D}_{T}=[-\lfloor T\rfloor,\lfloor T\rfloor]\cap\mathbb{Z}$. ∎

For example take $K=\mathbb{Q}$, $f=t^{2}(t-1)$. The noncyclic matrices are exactly the idempotents in the fiber. The trace eliminates the last diagonal entry. Checking the sum of principal two-by-two minors, the determinant and $X^{2}=X$ then gives the following totals.

$$\begin{array}[]{c|rrr}T&\text{cyclic}&\text{noncyclic}&N_{f}^{\Box}(T)\\ \hline\cr 1&600&87&687\\ 2&6864&447&7311\\ 3&26256&999&27255\end{array}$$

For a complex-place check take $K=\mathbb{Q}(i)$, $n=2$, $f=t^{2}$. The same counts at $T=1,2,3$ are $25,105,233$. They can be reproduced by enumerating triples in the Gaussian disk $\mathcal{D}_{T}$ satisfying $x^{2}+bc=0$. These tables check the finite-height identities. Numerical convergence to the repeated-primary asymptotic in degrees $n\geq 3$ has yet to be tested.

## Statements and Declarations

Use of AI tools. The authors used LLMs for proof-strategy discussions, exploratory computations, and editing. The authors take responsibility for the arguments and the final text.
