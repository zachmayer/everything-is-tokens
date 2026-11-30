---
url: https://arxiv.org/abs/2611.28594v1
published: 2026-11-21T06:01:17+00:00
source: arxiv
domain: science
license: CC0-1.0
---

# The chiral $M^{3,2}$ theory: partition functions beyond large-$N$ and quantum holography

We identify families of Bethe vacua in the chiral $M^{3,2}$ theory whose individual free energies grow as $N^{3/2}$. High-precision data support closed forms for their all-order perturbative $1/N$ expansions. At a distinguished mixed Chern–Simons coupling, the baryonic magnetic flux distinguishes members of this family of vacua. We also study the three-sphere partition function numerically in the ’t Hooft limit and Cardy limit, and propose an all-orders Airy formula. The four-derivative and one-loop corrections are precision tests of holography.

## I Introduction

For $N$ M2-branes probing the Calabi-Yau fourfold cone $X_{8}=C(Y_{7})$, where $Y_{7}$ is a Sasaki–Einstein manifold, the AdS/CFT correspondence defines the M-theory path integral in ${\rm AdS}_{4}\times Y_{7}$ by the supersymmetric gauge theory on its boundary. Supersymmetric localization reduces the field theory path integral to an ordinary integral, enabling black-hole microstate counting [7] and precision tests beyond the leading large-$N$ limit [19, 21, 20, 12, 13, 17].

We are interested in three specific field theory partition functions [28] amenable to supersymmetric localization: the topologically twisted index (TTI), which counts BPS states of a magnetic background; the superconformal index (SCI), which counts BPS states of a Kerr–Newman black hole; and the squashed-sphere partition function. Holomorphic factorization [3] indicates an underlying relation among them, which is manifest in the Cardy limit [25] and leads to the OSV-type relations [14]. These relations offer new insights into holography and ${\rm AdS}_{4}$ black holes.

For $M^{3,2}$, also known as $M^{1,1,1}$, the proposed gauge theory is a chiral quiver [47, 34, 6] whose long-range eigenvalue forces obstruct the usual large-$N$ analysis. Symmetrizing the sphere matrix model or counting chiral operators reproduces the leading $S^{3}$ free energy predicted by gravity [1, 29, 32, 44]. With suitable mixed Chern–Simons couplings, the low-energy SCI agrees with the supergravity spectrum [24, 29]. Assuming that the large-$N$ relation [36] between the TTI and sphere free energy extends to chiral quivers yields a leading TTI consistent with gravity [44, 37]. The geometry also predicts black-hole entropies with baryonic charge [38] and supplies data for an Airy-function proposal on the squashed sphere [23] (with which we find disagreement, see below). Despite this progress, how the expected $N^{3/2}$ free energy emerges from the original $M^{3,2}/\mathbb{Z}_{k}$ matrix model has remained unclear.

For chosen mixed-CS levels, we numerically obtain all Bethe roots at finite $N$ and follow them to larger $N$. Recent work starts from the saddle-point equations for the sphere free energy [42]. We start from the Bethe equations for the TTI, which are polynomial. This allows us to apply homotopy continuation to obtain a large set of solutions. We obtain seed solutions by applying Newton’s method to random initial guesses. We then track these solutions as the parameters vary along closed paths, which can reveal additional roots of the original equations. In this way, we can find almost all the Bethe roots with the expected large-$N$ behavior. Based on the Bethe roots, we also find a solution of the sphere saddle-point equations, which gives a precise, independent numerical test of the OSV-type relations.

The mixed-CS levels affect the solutions through the parameter $D$ defined in (A3). In this draft, we focus on $D=9$, where the structure of Bethe roots is especially clear: using the finite-$N$ solutions, we can identify all Bethe roots with the expected $O(N)^{3/2}$ scaling.

## II The theory and the Bethe Ansatz formula

Figure 1: The chiral $M^{3,2}$ quiver with ordinary Chern–Simons levels $(2k,-k,-k)$. Each set of three arrows represents the matter fields $X^{I}_{ab}$, $I=1,2,3$.

The matter content is summarized in Fig. 1. The gauge group is $U(N)_{1}\times U(N)_{2}\times U(N)_{3}$, with ordinary Chern–Simons (CS) levels $\kappa_{a}=(2k,-k,-k),\,a=1,2,3$. Three fields $X^{I}_{ab}$, labeled by flavor $I=1,2,3$, transform as $(\overline{\mathbf{N}}_{a},\mathbf{N}_{b})$ on each edge $(a,b)=(1,2),(2,3),(3,1)$, with superpotential $W=h_{W}\epsilon_{IJK}\operatorname{Tr}(X^{K}_{31}X^{J}_{23}X^{I}_{12})$. Mixed CS terms couple the three trace gauge fields. In this work, we choose $\Lambda_{aa}=3$, $\Lambda_{a\neq b}=-3/2$, which satisfy the parity-anomaly cancellation conditions. We work at the symmetric mesonic point with chemical potentials $\Delta_{I}=2\pi/3$ of the universal twist [2, 15] and leave baryonic mixing with the R-symmetry for future work.

The TTI is a supersymmetric partition function on $\Sigma_{\mathfrak{g}}\times S^{1}$, where the R-symmetry gauge field gives a topological twist on $\Sigma_{\mathfrak{g}}$. We introduce the fugacities and holonomies $x_{i}^{(a)}=e^{\mathrm{i}u_{i}^{(a)}}$, $P_{a}=\prod_{i}x_{i}^{(a)}$, and $y=e^{2\pi\mathrm{i}/3}$. The poles that contribute to the index are solutions to the Bethe Ansatz equations (BAE):

$$\mathcal{B}_{i}^{(a)}=-\bigl(x_{i}^{(a)}\bigr)^{\kappa_{a}}\left(\frac{P_{a}}{P_{b}}\right)^{3}\prod_{j}\left(\frac{1-yx_{j}^{(b)}/x_{i}^{(a)}}{1-y^{-1}x_{j}^{(c)}/x_{i}^{(a)}}\right)^{3}=1,$$

where $(a,b,c)$ is cyclic. The topological fugacities are chosen to be $\xi_{a}=(-1)^{N+1}$.

We focus on genus zero. The extension to $\mathfrak{g}>1$ is straightforward. At genus zero, localization gives [8, 9, 27]

$$\begin{gathered}Z_{\rm TTI}=\sum_{\alpha}Z_{\alpha},\qquad J=\frac{\partial\log\mathcal{B}}{\partial(\mathrm{i}u)},\\ Z_{\alpha}=\left.\frac{\mathcal{D}_{\rm vec}\prod_{I}\mathcal{D}_{I}^{1-\mathfrak{n}_{I}}\prod_{a}P_{a}^{\mathfrak{t}_{a}}}{\det J}\right|_{u_{\alpha}}.\end{gathered}$$

The sum is over regular Bethe vacua modulo eigenvalue permutations. Here $\mathcal{D}_{\rm vec}=\prod_{a,i\neq j}(1-x_{i}^{(a)}/x_{j}^{(a)})$ and $\mathcal{D}_{I}=e^{3\mathrm{i}N^{2}\Delta_{I}/2}/\prod_{(a,b),i,j}(1-e^{\mathrm{i}\Delta_{I}}x_{j}^{(b)}/x_{i}^{(a)})$. We use $\mathfrak{n}_{I}=(0,1,1)$ and initially $\mathfrak{t}_{a}=0$. Equal $\Delta_{I}$ make all $\mathcal{D}_{I}$ equal, so redistributing the chiral fluxes at fixed $\sum_{I}\mathfrak{n}_{I}=2$ leaves this expression unchanged.

The SCI is defined on $S^{2}\times_{\omega}S^{1}$ with rotational fugacity $e^{\mathrm{i}\pi\omega}$. In its Cardy limit $\omega\to\mathrm{i}0^{+}$, the same roots contribute [25, 12, 13]:

$$\log\mathcal{I}_{\alpha}=-\frac{\operatorname{Im}\mathcal{V}_{\alpha}}{\pi\omega}+\log|Z_{\alpha}|+\mathrm{i}\varphi_{\alpha}+O(\omega).$$

The Bethe potential is given by

$$\mathcal{V}_{\alpha}=-\tfrac{1}{2}u^{T}Ku-t\cdot S+\sum_{(a,b),i,j,I}f(u_{j}^{(b)}-u_{i}^{(a)}+\Delta_{I})+2\pi\ell\cdot u,$$

with $f(z)=\operatorname{Li}_{2}(e^{\mathrm{i}z})-z^{2}/4$, $S_{a}=\sum_{i}u_{i}^{(a)}$, $K_{ai,bj}=\kappa_{a}\delta_{ab}\delta_{ij}+\Lambda_{ab}$, and $e^{\mathrm{i}t_{a}}=\xi_{a}$. The integer vector $\ell$ selects a stationary sheet. $\varphi_{\alpha}$ denotes an overall phase.

## III The large-$N$ numerics

We use homotopy continuation to find Bethe roots at finite $N$ [50] and track them to higher rank with high precision. Figure 2 shows two examples.

Figure 2: Numerical Bethe roots at $N=299$ for (a) the equal-phase $q=0$ and (b) the clock-phase $q=4$ families. Colors and symbols distinguish nodes. The imaginary coordinate is scaled by $\sqrt{N}$. Dashed lines mark the limiting endpoints $\pm T$.

### III.1 Structure of the roots

Focusing on $k=1$, we identify families of Bethe roots labeled by an integer $q=0,1\mod{3}$. For the two remainders of $q$, the central phases of the roots coincide or form a three-step clock, respectively, as illustrated in Fig. 2. In both cases, a branch consists of a broad linear core region which joins two sharply clustered tails through curved transition regions.

The leading imaginary distribution is common to these families. We introduce $t$ to parameterize the rescaled imaginary part of $u_{i}^{(a)}$ in the core region:

$$u^{(a)}=u_{c}+\mathrm{i}\sqrt{N}t+a_{v}t+\phi_{a}+\mathrm{i}\zeta_{a}/\sqrt{N}+\cdots,$$

where $u_{c}$ is the central root of node 1. The sign of the common slope $a_{v}=\pm\frac{\sqrt{3}q}{18}$ depends on the remainder of $q$ modulo three. The relative phases $\phi_{a}$ vanish for the equal-phase core and take the values $(0,2\pi/3,-2\pi/3)$ for the clock core. The special case is $q=0$, for which the core is vertical in the $u$-plane.

As shown in Fig. 3, the distribution of $t\equiv{\rm Im}(u)/N^{1/2}$ has density

$$\displaystyle\rho(t) \displaystyle=\rho_{c}\mathbf{1}_{(-T,T)}+\frac{1}{6}[\delta(t-T)+\delta(t+T)],$$

$$\displaystyle\rho_{c} \displaystyle=\frac{\sqrt{3}}{2\pi},\quad T=\frac{2\pi}{3\sqrt{3}}.$$

Figure 3: Core interlacing and density for the $D=9$, $q=0$ vacuum at $N=299$. (a) Histogram of all $3N$ roots, normalized by $3N\,\Delta t$ for bin width $\Delta t$. The dashed curve is Eq. (6) averaged over the same bins. (b) Roots near the center $u_{c}=0$. Successive roots cycle through nodes $1,3,2$ in increasing $t$.

Two thirds of the roots occupy the core, and one sixth accumulates at each tail. Chiral-operator counting predicted the same normalized density in the sphere-partition function [32], we further resolve the internal structure of the tail clusters: distances $\epsilon$ from the boundary are exponentially small, $|\epsilon|=e^{-\sqrt{N}Y}$. Its logarithm remains of order $\sqrt{N}$, so the tail contributes to the leading free energy despite collapsing to a point in (6). The tail distribution in $Y$ has density $\sigma(Y)=9(T-Y)/(4\pi^{2})$ for $0<Y<T$.

The residual long-range force plays an important role in the large-$N$ BAE. Summing the small relative displacements $\zeta_{a}$ in (5) over $N$ roots produces an order-$\sqrt{N}$ force that balances the force from the CS terms. The large-$N$ BAE give

$$\kappa_{a}+3\rho_{c}(\zeta_{b}-\zeta_{c})=0,\qquad(\zeta_{1},\zeta_{2},\zeta_{3})=\frac{(0,-1,1)}{3\rho_{c}}.$$

This structure is consistent with the numerical results in Fig. 3. Core–tail matching and normalization fix $T$, and a finite Bethe branch integer fixes the remaining tilt $a_{v}$. A detailed treatment of the large-$N$ BAE will be reported later [51].

### III.2 Closed-form expressions for the indices

We continue the families labeled by $q$ at $k=1$ to generic $k$. We introduce $Q_{q}(k)=q$ for equal-phase roots and $Q_{q}(k)=q-2(k-1)$ for clock-phase roots. With $F_{q}(N,k)=-\log|Z_{q}^{\rm TTI}(N,k)|$ and $a(k)=16\sqrt{k}\pi/(9\sqrt{3})$, we find strong numerical evidence for the closed-form expression

$$\displaystyle F_{q}^{\rm pert}(N,k)={} \displaystyle a(k)\left[\widehat{N}_{q}(k)^{3/2}+\mathfrak{c}(k)\widehat{N}_{q}(k)^{1/2}\right]$$

$$\displaystyle+\frac{1}{2}\log\widehat{N}_{q}(k)-\hat{f}_{0}(k),$$

with shifted membrane charge and relative coefficient

$$\displaystyle\widehat{N}_{q}(k) \displaystyle=N+\frac{7k}{36}+\frac{1}{4k}-\frac{Q_{q}(k)^{2}}{108k},$$

$$\displaystyle\mathfrak{c}(k) \displaystyle=\frac{1}{k}\left(\frac{Q_{q}(k)^{2}}{72}-\frac{3}{4}\right).$$

The constant is

$$\displaystyle-\hat{f}_{0}={} \displaystyle 9\mathcal{A}_{\rm ABJM}(2k)-\frac{27\zeta(3)}{2\pi^{2}}k^{2}$$

$$\displaystyle+\frac{3}{2}\log k+\log(6\sqrt{3}),$$

where $\mathcal{A}_{\rm ABJM}$ is the ABJM constant-map function [19]. In the large-$k$ expansion of $\hat{f}_{0}(k)$, the $\log k$ term exactly cancels. Expanding the shifted rank gives

$$\displaystyle F_{q}^{\rm pert}(N,k)={} \displaystyle a(k)N^{3/2}+a(k)\frac{7k^{2}-9}{24k}N^{1/2}$$

$$\displaystyle+\frac{1}{2}\log N-\hat{f}_{0}(k)+O(N^{-1/2}).$$

The leading coefficient equals the gravitational prediction. At fixed $k$, the first correction and logarithm are also independent of $q$; different $q$ enter only at $N^{-1/2}$. For $q\in 3\mathbb{N}$, the $q$ and $-q$ branches share a perturbative formula. Their roots and complex phases can still differ.

The high-precision data also support

$$\frac{\operatorname{Im}\mathcal{V}_{q}^{\rm pert}(N,k)}{2\pi}=\frac{a(k)s_{q}}{4}\widehat{N}_{q}(k)^{3/2}+\hat{g}_{0}(k),$$

where

$$s_{q}=(-1)^{q\,{\rm mod}\,3},\qquad\hat{g}_{0}(k)=-s_{q}\frac{9k^{2}\zeta(3)}{2\pi^{2}}.$$

Fig. 4 shows the exponential decay of the deviations from both closed expressions at $k=1$, consistent with nonperturbative instanton corrections. Rank-independent terms in Bethe observables have also been reconstructed for other M2-brane theories [35, 41, 39, 40].

Figure 4: Numerical differences for $k=1$ Bethe roots. (a) Absolute differences between single-vacuum TTI and Eq. (8); the dotted line marks the uncertainty in $C$. (b) Absolute differences between Bethe potentials and Eq. (12).

Eqs. (3), (8), and (12) determine the first two orders of the Cardy expansion of the SCI, to all perturbative orders in $1/N$:

$$\displaystyle-\log\mathcal{I}_{q}^{\rm pert}(N,k)={} \displaystyle\frac{s_{q}a(k)}{2\omega}\widehat{N}_{q}(k)^{3/2}-\frac{9s_{q}k^{2}\zeta(3)}{\pi^{2}\omega}$$

$$\displaystyle+F_{q}^{\rm pert}(N,k)-\mathrm{i}\varphi_{q}+O(\omega).$$

The $+\frac{1}{2}\log N$ in $-\log Z$ agrees with the universal genus-zero gravitational logarithm [46, 49, 16]. This quantum test is sharper than matching the classical $N^{3/2}$ power.

General topological fluxes $\mathfrak{t}_{a}$ multiply each vacuum contribution by $\prod_{a}P_{a}^{\mathfrak{t}_{a}}$ [26], shifting its free energy by $\Delta F_{q}=\sum_{a}\mathfrak{t}_{a}\operatorname{Im}S_{a}$. For the reflection-symmetric roots studied here, $\operatorname{Im}S_{1}=0$ and the product of the Bethe equations gives $\operatorname{Im}S_{2}=-\operatorname{Im}S_{3}$. The magnitude of each contribution thus depends only on the baryonic flux combination $\mathfrak{t}_{2}-\mathfrak{t}_{3}$. [45] Using the numerical roots, we find

$$\displaystyle\Delta F_{q} \displaystyle=-\frac{\mathfrak{t}_{2}-\mathfrak{t}_{3}}{2}\operatorname{Im}(S_{3}-S_{2})$$

$$\displaystyle\simeq-(\mathfrak{t}_{2}-\mathfrak{t}_{3})\frac{\pi Q_{q}(k)}{27\sqrt{3k}}\sqrt{\widehat{N}_{q}(k)}.$$

This distinguishes roots with different $Q_{q}(k)$. The bulk interpretation of this branch-dependent response to baryonic magnetic flux remains open.

## IV Four-derivative corrections, Airy conjecture, and OSV relations

The $q=0$ Bethe root is special: it is stationary under baryonic chemical potential, and its slope vanishes, as does that of the sphere saddle. These observations motivate identifying it with the universal sector [2].

Consistent truncation of 11d supergravity on the internal space $M^{3,2}$ gives four-dimensional gauged supergravity [22]. In the framework of 4d $\mathcal{N}=2$ gauged supergravity, the first correction to the Gibbons-Hawking action comes from curvature-squared interactions. Matching the $N^{1/2}$ terms of the TTI and SCI fixes the two combinations entering its minimal-sector on-shell action [10, 11]:

$$\displaystyle I_{4\partial}(\mathcal{M})=a(k)\bigg[ \displaystyle\mathcal{F}N^{3/2}$$

$$\displaystyle+\left(\frac{7k^{2}+9}{24k}\mathcal{F}-\frac{3}{8k}\chi\right)N^{1/2}\bigg]+o(N^{1/2}).$$

Here $\mathcal{F}$ is the normalized classical action, and $\chi$ is the Euler characteristic. This expression applies to every background $\mathcal{M}$.

For a squashed sphere with $Q=b+b^{-1}$, its bulk has $\mathcal{F}=Q^{2}/4$ and $\chi=1$. Assuming the proposed Airy form [17] and identifying the $q=0$ vacuum with the universal sector, we use the index data in Eqs. (8) and (14) to fix the squashed-sphere coefficients $\mathcal{B}$ and $\mathcal{C}$ that holds for general $b$:

$$\displaystyle Z_{S_{b}^{3}}^{\rm pert}(k)=e^{\mathcal{A}(b,k)}\mathcal{C}^{-1/3}\operatorname{Ai}[\mathcal{C}^{-1/3}(N-\mathcal{B})],$$

$$\displaystyle\mathcal{C}=\frac{27}{4\pi^{2}kQ^{4}},\qquad\mathcal{B}=-\frac{7k}{36}-\frac{1}{4k}+\frac{1}{kQ^{2}}.$$

Our precise result disagrees with the $M^{1,1,1}$ formula of [23], which gives $\mathcal{B}=Q^{-2}-2/9$ at $k=1$. The OSV-type relations below determine the small-$b$ expansion of $\operatorname{Re}\mathcal{A}(b,k)$ through order $b^{0}$, as given in (21).

The OSV-type relations join two sphere contributions to form an index [48, 14]. With $U_{\pm}=(1\pm\omega)^{2}/\omega$, $\rho_{\pm}=(4\pi^{2}kU_{\pm}^{2}/27)^{1/3}$, and $X_{\pm}=\widehat{N}_{0}(k)\mp(kU_{\pm})^{-1}$, these relations read

$$\displaystyle\mathcal{I}_{{\rm SCI},0}^{\rm pert}(\omega;k) \displaystyle\simeq\mathcal{N}_{\rm SCI}\rho_{+}^{2}\operatorname{Ai}(\rho_{+}X_{+})^{2},$$

$$\displaystyle Z_{{\rm TTI},0}^{\rm pert}(\omega;k) \displaystyle\simeq\mathcal{N}_{\rm TTI}\rho_{+}\zeta_{A}\rho_{-}\operatorname{Ai}(\rho_{+}X_{+})\operatorname{Ai}(\zeta_{A}\rho_{-}X_{-}),$$

with $\zeta_{A}=e^{\pm 2\pi\mathrm{i}/3}$ from lateral continuation of the second sphere factor. This rotation cancels the $1/\omega$ poles of the Airy exponents in the TTI. In the Cardy limit $\omega\to 0^{+}$, matching the SCI to Eq. (14) and the unrefined TTI to Eq. (8) gives

$$\displaystyle\operatorname{Re}\log\mathcal{N}_{\rm SCI} \displaystyle=-\frac{2\hat{g}_{0}(k)}{\omega}+\log\!\left(\omega\sqrt{\frac{108}{k}}\right)$$

$$\displaystyle+\hat{f}_{0}(k)+O(\omega).$$

$$\operatorname{Re}\log\mathcal{N}_{\rm TTI}=\log\!\left(\omega\sqrt{\frac{108}{k}}\right)+\hat{f}_{0}(k)+O(\omega).$$

The OSV-type relation identifies $\operatorname{Re}\log\mathcal{N}_{\rm SCI}$ with the sum of $\operatorname{Re}\mathcal{A}$ for the two sphere saddles at $b^{2}=\omega$. Equation (19) then gives

$$\displaystyle\operatorname{Re}\mathcal{A}(b,k) \displaystyle=-\frac{\hat{g}_{0}(k)}{b^{2}}+\log b$$

$$\displaystyle+\frac{\hat{f}_{0}(k)}{2}+\frac{1}{4}\log\frac{108}{k}+O(b^{2}),$$

with $\hat{f}_{0}$ in (10) and $\hat{g}_{0}$ in (13).

## V Squashed sphere partition function

In this section, we give independent strong evidence supporting the Airy conjecture (17).

### V.1 The ’t Hooft limit with no squashing

For vanishing masses and Fayet–Iliopoulos sources, and a common trial R-charge $r=2/3$ for all chiral multiplets, the round-sphere partition function is [43, 42]

$$\displaystyle Z_{S^{3}} \displaystyle=\frac{1}{(N!)^{3}}\int\prod_{ai}\frac{d\lambda_{ai}}{2\pi}\,e^{\mathrm{i}\lambda^{T}K\lambda/(4\pi)+3\sum_{a,i,j}\ell(z_{aij})}$$

$$\displaystyle\times\prod_{a,i<j}4\sinh^{2}\!\frac{\lambda_{ai}-\lambda_{aj}}{2},$$

where $z_{aij}=\frac{1}{3}+\frac{\mathrm{i}}{2\pi}(\lambda_{a+1,j}-\lambda_{ai})$, $\ell^{\prime}(z)=-\pi z\cot(\pi z)$, and $\ell(0)=0$; $K$ is the CS matrix defined below (4). Denoting the integrand by $e^{-\mathcal{S}}$, we solve $\partial\mathcal{S}/\partial\lambda_{ai}=0$ for all complex eigenvalues. Motivated by the large-$N$ relation between the saddles and Bethe roots [36], we use Bethe roots as initial guesses and then apply Newton correction and rank continuation. At $k=1$, we find a smooth single-cut saddle, seeded by $q=0$ (Fig. 5).

Figure 5: The smooth and connected sphere saddle at $N=401$, with complex eigenvalues; node symbols match Fig. 2.

We also continue it in $k$ to probe the ’t Hooft limit, where $N,k\to\infty$ with $\lambda=N/k$ fixed. Following Refs. [31, 17], we first fit the planar free energy $F_{0}$ in the genus expansion:

$$F_{S^{3}}=\sum_{{\tt g}}F_{\tt g}(\lambda)N^{2-2{\tt g}}.$$

Then we focus on the $\lambda$-dependence of the planar free energy $F_{0}$. Up to corrections of order $e^{-\#\sqrt{\lambda}}$, we find strong numerical evidence for the following expression:

$$F_{0,\rm pert}=\frac{1}{\lambda^{2}}\left[\frac{16\pi}{9\sqrt{3}}\left(\lambda+\frac{7}{36}\right)^{3/2}-\frac{18\zeta(3)}{\pi^{2}}\right].$$

The shift and constant are consistent with the Airy conjecture.

### V.2 The extremal squashing limit

In the Cardy limit $b\rightarrow 0$, the partition function simplifies as the double-sine function appearing in the original localisation integral [33] admits a small-$b$ expansion. [17] The expansion of constant map (21) can be numerically reproduced by taking the difference between the full numerical integral and the Airy function. We get not only a full consistency, but also further subleading terms: denoting $\operatorname{Re}\mathcal{A}(b,k)=\log b+\sum_{i}\mathcal{A}_{(i)}b^{i}$, one has

$$\displaystyle\mathcal{A}_{(2)} \displaystyle=-9k\mathcal{A}_{\rm ABJM}^{\prime}(2k)-\frac{7}{4},$$

$$\displaystyle\mathcal{A}_{(4)} \displaystyle=-9k^{2}\,\mathcal{A}_{\rm ABJM}^{\prime\prime}(2k)+\frac{9k}{2}\,\mathcal{A}_{\rm ABJM}^{\prime}(2k)+\frac{5}{4}.$$

## VI Outlook

One extension is to vary the chemical potentials. For the $q=0$ root, the peaks in the density function (6) are resolved. Introducing $\widehat{\Delta}_{I}\equiv\Delta_{I}/\pi$ and

$$S=\sum_{I<J}\widehat{\Delta}_{I}\widehat{\Delta}_{J},\quad P=\prod_{I=1}^{3}\widehat{\Delta}_{I},\quad\widehat{N}\equiv N+\frac{7k}{36}+\frac{S}{18kP},$$

we find numerically

$$\displaystyle\frac{{\rm Im}\,\mathcal{V}_{0}}{2\pi} \displaystyle\simeq\frac{\pi\sqrt{k}P}{\sqrt{S}}\widehat{N}^{3/2}+\hat{g}_{0}(k,\widehat{\Delta}),$$

$$\displaystyle-\log|Z_{0}^{\rm TTI}| \displaystyle\simeq A_{k}\widehat{N}^{3/2}-B_{k}\widehat{N}^{1/2}+\tfrac{1}{2}\log\widehat{N}-\hat{f}_{0}(k,\widehat{\Delta},\mathfrak{n}),$$

up to exponentially suppressed corrections, with

$$\displaystyle A_{k} \displaystyle=\frac{\pi\sqrt{k}\,P}{\sqrt{S}}\sum_{I=1}^{3}\frac{\mathfrak{n}_{I}}{\widehat{\Delta}_{I}}\left(1+\frac{P}{S\widehat{\Delta}_{I}}\right),$$

$$\displaystyle B_{k} \displaystyle=\frac{\pi}{36\sqrt{kS}}\sum_{I=1}^{3}\mathfrak{n}_{I}\left(4-3S+\frac{2S^{2}}{P}+\frac{6P}{\widehat{\Delta}_{I}^{2}}\right).$$

The leading term in the TTI agrees exactly with Ref. [44]. A complete survey, as carried out in Ref. [50] remains open.

Another direction is to vary the mixed CS levels so that the parameter $D$ in Eq. (A3) differs from the value $D=9$ studied above. For general $D\neq 9$ and $k=1$, we identify Bethe roots with the following genus-zero free energy:

$$-\log|Z_{\rm TTI}^{\rm pert}|=a^{\prime}\left[\widehat{N}^{3/2}+\mathfrak{c}\widehat{N}^{1/2}+\mathfrak{d}\widehat{N}^{-1/2}\right]+\log\widehat{N}-\hat{f}_{0},$$

with the additional $\widehat{N}^{-1/2}$ term. A remaining puzzle is that the logarithmic term differs from the bulk prediction [46] by $(1-\mathfrak{g})/2$. We also identify Bethe roots whose imaginary parts scale as $O(N^{2/3})$ or $O(N)$, suggesting additional heavy sectors with an open gravitational interpretation.

Our Airy formula (17) predicts the bulk grand potential:

$$J_{\mathrm{pert}}^{M^{3,2}}(\mu;b,k)=\frac{9\,\mu^{3}}{4\pi^{2}kQ^{4}}+\left(-\frac{7k}{36}-\frac{1}{4k}+\frac{1}{kQ^{2}}\right)\mu+\mathcal{A},$$

with $\mathcal{A}$ in (21). From the bulk side, independent calculations using equivariant localization or the $\mu$-ensemble could test our results beyond leading order [5, 4, 30, 18].

###### Acknowledgements.

I thank Nikolay Bobev, Zhongwu Chen, and Ziruo Zhang for discussions, and especially Nikolay Bobev for comments on the draft. I would like to thank Nikolay Bobev, Pieter-Jan de Smet, Junho Hong, and Valentin Reys for collaborations on related projects. This work is supported by NSFC grant No. 12675092, 12175237.

## Appendix A Mixed Chern–Simons levels

Levels and relative node directions.— The ordinary Chern–Simons levels $(2k,-k,-k)$ allow additional couplings among the three $U(1)$ gauge fields $\mathrm{Tr}\,A_{a}$, parametrized by a symmetric matrix $\Lambda_{ab}$:

$$S_{\rm tr}=\frac{1}{4\pi}\sum_{a,b}\Lambda_{ab}\int\operatorname{Tr}A_{a}\wedge d\operatorname{Tr}A_{b},\qquad\Lambda^{T}=\Lambda.$$

In the symmetric determinant regularization, parity-anomaly cancellation requires $K_{AB}+\tfrac{1}{2}\sum_{\Phi}\sum_{\rho\in R_{\Phi}}\rho_{A}\rho_{B}\in\mathbb{Z}$, where $A=(a,i)$ labels a Cartan generator. The matter contribution is $3N$ on the diagonal and $-3/2$ between distinct nodes. Thus $\Lambda_{aa}\in\mathbb{Z}$ and $\Lambda_{a\neq b}\in\mathbb{Z}+\tfrac{1}{2}$ [6].

We further impose $\Lambda e=0$, with $e=(1,1,1)^{T}$, so that the mixed CS terms induce no additional gauge charge on monopoles carrying identical fluxes at all three nodes. This is independent of anomaly cancellation. The allowed matrices are [29]

$$\Lambda=\frac{1}{2}\begin{pmatrix}2l_{1}&-l_{1}-l_{2}+l_{3}&-l_{1}+l_{2}-l_{3}\\ -l_{1}-l_{2}+l_{3}&2l_{2}&l_{1}-l_{2}-l_{3}\\ -l_{1}+l_{2}-l_{3}&l_{1}-l_{2}-l_{3}&2l_{3}\end{pmatrix},$$

with integer $l_{a}$ and odd $\sum_{a}l_{a}$. Define $p=(2,-1,-1)^{T}$, $v=(0,-1,1)^{T}$ and

$$D\equiv v^{T}\Lambda v=-l_{1}+2l_{2}+2l_{3},\quad d=l_{2}-l_{3},\quad l_{0}=l_{1}-D/3.$$

Writing $\Lambda_{*}=\Lambda(1,1,1)$ gives

$$\displaystyle\Lambda \displaystyle=\Lambda_{\rm ref}+\frac{l_{0}}{4}pp^{T}+\frac{d}{4}(pv^{T}+vp^{T}).$$

Thus $D$ measures the coupling in the relative direction $v$, while $d$ mixes the two relative directions. The main text uses the physical representative $3\Lambda_{*}$ at $D=9$. The reference matrix $\Lambda_{\rm ref}\equiv(D/3)\Lambda_{*}$ is anomaly-admissible only for odd integer $D/3$; at $D=0$ we instead use $\Lambda_{0}=\Lambda(2,1,0)$.

Why only $D$ matters?.— Denote $S_{a}=\sum_{i=1}^{N}u_{i}^{(a)}$. At fixed sources, the product of the Bethe equations (1) gives $kp^{T}S=2\pi\widehat{m}$, with $\widehat{m}\in\mathbb{Z}$. We consider regular Bethe roots for which the phases $u_{i}^{(a)}$ can be chosen so that $p^{T}S=0$. For every physical root this is true at $k=1$: shifting one node-2 holonomy by $2\pi\widehat{m}$ changes no fugacity. At integer $k>1$, it is available only in the class $\widehat{m}=0\pmod{k}$.

For a reference root $u$ at $\Lambda_{\rm ref}$, the corresponding root at $\Lambda$ is

$$u_{i}^{\prime(a)}=u_{i}^{(a)}+z_{0},\qquad z_{0}=-\frac{d}{4k}(S_{3}-S_{2}).$$

This is because, on $p^{T}S=0$, Eq. (A4) changes the trace force by $(\Lambda-\Lambda_{\rm ref})S=d(v^{T}S)p/4$. The ordinary CS force changes by $kz_{0}p$, and the cancellation fixes $z_{0}$ above. All matter arguments remain unchanged. Consequently $l_{0}$ leaves the roots unchanged and $d$ translates their common center.

The shift in Eq. (A5) also preserves the Jacobian determinant. To see why, use $h=2S_{1}-S_{2}-S_{3}$ as one coordinate and replace one logarithmic Bethe equation by the sum of all of them. In this sum the matter terms cancel pairwise, and the mixed CS terms cancel because $\Lambda e=0$. So fixed sources, the sum of the logarithmic Bethe equations obeys $\delta[-i\sum_{a,i}\log\mathcal{B}_{i}^{(a)}]=k\,\delta h$. Expanding the determinant along the row of $h$ leaves the same factor $k$ in both theories and a determinant computed at fixed $h$.

We can fix $h=0$, Eq. (A5) identifies the remaining equations. In coordinates given by the mean holonomy and independent holonomy differences, the map shifts the mean by $z_{0}$ and leaves all differences fixed. Since $z_{0}$ depends only on the difference $S_{3}-S_{2}$, this change of variables has unit determinant. Thus at corresponding roots,

$$\det J_{\Lambda}(u^{\prime})=\det J_{\rm ref}(u).$$

The vector and matter factors depend only on holonomy differences. Each $P_{a}=e^{\mathrm{i}S_{a}}$ acquires a factor $e^{\mathrm{i}Nz_{0}}$, so the topological flux insertion gives

$$\frac{Z^{\Lambda}_{u^{\prime}}}{Z^{\rm ref}_{u}}=\exp\!\left(\mathrm{i}Nz_{0}\sum_{a}\mathfrak{t}_{a}\right).$$

Corresponding single-vacuum weights therefore agree when $\sum_{a}\mathfrak{t}_{a}=0$, at any genus with matching chiral fluxes.

Logarithmic corrections at $D=9$.— At $k=1$, consider the auxiliary path $\Lambda(D)=\Lambda_{0}+(D/4)vv^{T}$. Set $w=\mathrm{i}u$ and $R=\sum_{i}(w_{i}^{(2)}-w_{i}^{(3)})$. The added CS term shifts the logarithmic Bethe equations at nodes 2 and 3 by $+DR/4$ and $-DR/4$, respectively. Adding opposite sources $+\zeta$ and $-\zeta$ to the $\Lambda_{0}$ equations at these nodes gives the same root when $\zeta=DR/4$. Varying $\zeta$ along a branch of the source equations defines $\chi=-dR/d\zeta$. If their Jacobian $J_{\rm src}$ at fixed $\zeta$ is invertible, the rank-one determinant identity gives

$$\det J(D)=\det J_{\rm src}\left(1+\frac{D\chi}{4}\right).$$

This identity is exact. For a genus-zero residue it contributes $\log|1+D\chi/4|$ to $F$. We numerically find that

$$\chi=-\frac{4}{9}+\chi_{1}N^{-1/2}+o(N^{-1/2}),\qquad\chi_{1}\neq 0,$$

then the constant part $1-D/9$ cancels at $D=9$ and this contribution becomes $-\tfrac{1}{2}\log N+O(1)$. This explains the correct logarithmic coefficient at $D=9$.
