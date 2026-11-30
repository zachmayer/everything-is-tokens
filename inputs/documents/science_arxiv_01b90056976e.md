---
url: https://arxiv.org/abs/2611.32437v1
published: 2026-11-24T11:35:54+00:00
source: arxiv
domain: science
license: CC-BY-4.0
---

# Romans Mass from a $\mathrm{GL}(1,\mathbb{R})$ Topological Field Theory with Boundary

We construct an eleven-dimensional topological field theory with boundary whose edge modes are the dilaton and form fields of type IIA supergravity, including the Romans mass. The bulk action is the Chern–Simons functional of the superalgebra of the doubled formalism, completed by two brackets that are invisible in ten dimensions; it is unique up to normalization, contains no potentials, and the metric enters only through a boundary term. The Romans mass is the boundary value of a zero-form, like the other field strengths: it is varied, and its equation of motion is an eleven-form Gauss law with no ten-dimensional counterpart. The boundary term breaks the $GL(1,\mathbb{R})$ gauge symmetry to $O(1)$: the dilaton is the edge mode on $GL(1,\mathbb{R})/O(1)$, and $(-1)^{F_{L}}$, which reverses the Romans mass, becomes a gauge symmetry. The holonomies of the flat connection are monodromies of the dilaton and of $(-1)^{F_{L}}$, fixed classically by the D8-brane charges when the mass is nonzero, and the hypersurface dual to the $O(1)$ holonomy can end on reflection seven-branes. Since no field is self-dual, the reduction gives Romans’ action off shell, while other boundary conditions of the same bulk give massless type IIA and dual formulations.

## 1 Introduction

Massive type IIA supergravity [1] differs from the other ten-dimensional supergravities by a mass parameter $m$. In the supergravity action, $m$ is a constant, fixed once and for all. In string theory, it is the flux of a zero-form RR field strength $F_{0}$: it is quantized, and it jumps across D8-branes [2, 3, 4]. A description that holds on both sides of a D8-brane must therefore treat $m$ as a field. This requires a nine-form potential [3], and leads to the democratic formulation [5], in which every RR field strength, including $F_{0}$, appears together with its dual. Its action, however, is a pseudo-action: the duality relations are not among its equations of motion, and must be imposed by hand. A genuine duality-symmetric action that includes the Romans mass, the dilaton and their duals was constructed in the PST formalism [6], at the price of an auxiliary scalar that enters non-polynomially, as in the analogous type IIB action [7]. Democratic actions with auxiliary fields [8] and democratic pseudo-actions that include the scalars [9] have also been given. Polynomial, manifestly Lorentz-invariant actions for self-dual and duality-symmetric fields have been given in Sen’s formulation [10, 11], and, in terms of potentials, in flat [12] and curved [13] spacetime.

A different route is to regard the ten-dimensional fields as the boundary values of a topological field theory in one higher dimension. The idea originates in the study of chiral scalars [14] and of chiral or duality-invariant form fields [15, 16], which are most naturally defined through a topological bulk [17, 18, 19, 20, 21, 22, 23, 24, 25]. In the bulk, a form and its dual are canonically conjugate, no metric is needed, and the duality relation becomes a boundary condition, which a metric-dependent boundary term makes follow from the variational principle [19, 24, 26]. An early example is Ref. [27], which related higher-rank Chern–Simons theories in twelve and eleven dimensions to the form-field sectors of eleven-dimensional supergravity and of massless type IIA and type IIB, with the scalars entering through their derivatives; there, the duality relations are imposed as boundary conditions, without a boundary term. Genuinely democratic actions have since been obtained for the form fields of eleven-dimensional supergravity [26, 28] and for the RR fields of type II supergravities, either on a fixed NSNS background [29], or with the NSNS fields, the dilaton and gravity added non-democratically [26]. Eleven-dimensional topological theories of the type IIA fields also appear in the SymTFT literature [30, 31]: in the symmetry descent of Ref. [31], $H_{3}$ is a classical background, and in M-theory, this role is played by a twelve-dimensional BF theory with a cubic term and a metric-dependent boundary term [32]. Scalars fit into the same framework: scalars on a coset $G/H$ are the edge modes of a topological gauge theory with gauge group $G$, broken to $H$ on the boundary [33, 34, 35, 36, 37].

In Ref. [38], we combined these two constructions for type IIB supergravity. The theory is defined on an eleven-manifold $M_{11}$ with boundary $M_{10}$. Its fields are forms $A_{p}$, one for each multiplet of field strengths of democratic type IIB, of the same degree and in the same representation of $\mathrm{SL}(2,\mathbb{R})$. The one-form $A_{1}$ is an $\mathrm{SL}(2,\mathbb{R})$ connection, which the equations of motion require to be flat, and the other forms couple to it; in Ref. [27], the scalars enter instead through the two one-forms ${\rm d}\phi$ and $e^{\phi}{\rm d}\chi$. The bulk action is topological, and its equations of motion, the Gauss laws, reduce on $M_{10}$ to the Bianchi identities. A boundary term, the only place where the metric enters, breaks $\mathrm{SL}(2,\mathbb{R})$ to $\mathrm{SO}(2)$. The axion–dilaton then arises as the edge mode on $\mathrm{SL}(2,\mathbb{R})/\mathrm{SO}(2)$, and the boundary equations of motion are the duality relations, including the self-duality of the five-form. Since the action involves the flat connection and not the axion–dilaton itself, S-duality monodromies are holonomies. The five-form, being its own dual, cannot be eliminated off shell, so that the reduction to the boundary gives the type IIB pseudo-action only after solving the Gauss laws of the bulk, including that of the five-form itself.

Here we carry out this construction for massive type IIA. The gauge group is now abelian, $G=\mathrm{GL}(1,\mathbb{R})\cong\mathbb{R}^{+}\times\mathrm{O}(1)$: the factor $\mathbb{R}^{+}$ is the scaling symmetry that shifts the dilaton, and $\mathrm{O}(1)\cong\mathbb{Z}_{2}$ will turn out to be generated by $(-1)^{F_{L}}$. Our main result is the action $S_{\rm bTFT}=S_{\rm TFT}+S_{\rm b}$ of Eqs. (1)–(2). Its fields are forms $A_{p}$, one for each field strength of democratic type IIA and of the same degree. They include a flat $\mathrm{GL}(1,\mathbb{R})$ connection $A_{1}$ for the dilaton and a zero-form $A_{0}$ for the Romans mass, whose constancy is a Gauss law. The bulk term $S_{\rm TFT}$ is topological, polynomial, free of auxiliary fields and potentials, and fixed by the gauge algebra. The boundary term $S_{\rm b}$ breaks $\mathrm{GL}(1,\mathbb{R})$ to $\mathrm{O}(1)$, so that the dilaton is the edge mode on $\mathrm{GL}(1,\mathbb{R})/\mathrm{O}(1)\cong\mathbb{R}^{+}$. This term is an input: it is assumed to be quadratic, and three combinations of its coefficients are chosen so as to reproduce type IIA, where supersymmetry fixes them (Sec. 2.2). What follows from the bulk alone are the ratios $\frac{5}{2}:\frac{3}{2}:\frac{1}{2}:-1$ of the dilaton couplings of $F_{0}$, $F_{2}$, $F_{4}$ and $H_{3}$, the Stückelberg couplings, and the relative coefficients of the Chern–Simons terms.

The construction continues the approach of Refs. [26, 38], and rests on three features. First, as in Ref. [26], each form and its dual enter the bulk term symmetrically, and the boundary term treats them alike; it is this choice that makes the boundary conditions the duality relations. Second, as in Ref. [38], a one-form is part of the bulk: it is a flat connection, under which the other forms are charged, and the scalars arise from it as edge modes when the boundary term breaks the gauge symmetry. This non-abelian connection and its breaking were the key ingredients of Ref. [38]. Third, and this is the key new ingredient here, the zero-form $A_{0}$, which has no counterpart in type IIB or in Ref. [27], is a field like the others. Varying it gives a Gauss law of degree eleven, which has no ten-dimensional counterpart. Its integral over the bulk is the condition that the action be stationary with respect to the Romans mass; for nonzero Romans mass, this condition already follows from the other field equations (Sec. 4.4). Being a zero-form, $A_{0}$ could in principle enter non-polynomially; the action considered here is cubic. The zero-form matters beyond ten dimensions. In lower-dimensional supergravities, the deformation parameters of a gauging sit at the same degree, paired with top forms, and the gauging produces a scalar potential; in ten dimensions, $A_{0}$ already gives the potential term of Romans’ theory. Lower-dimensional maximal supergravities will be treated along these lines in a forthcoming paper [39]. The construction is still limited in scope: the metric remains a fixed background, fermions are not included, and the one-loop coupling $B_{2}\wedge X_{8}$ [40, 41], tied to the anomaly of the NS5-brane, is yet to be incorporated. The eleven-dimensional topological action of Ref. [30] includes it through a term $H_{3}\wedge X_{8}$, but in our action such a term would break the $\mathbb{R}^{+}$ gauge symmetry, as expected for a one-loop correction (Sec. 4.2).

The paper is organized as follows. Section 2 presents the action, its local $\mathrm{GL}(1,\mathbb{R})$ symmetry, its Gauss laws, and the boundary conditions implied by the boundary term. Section 3 carries out the reduction to the boundary. Section 4 identifies the result with Romans’ action, whose Chern–Simons terms, including the $B_{2}^{5}$ term, descend from a single cubic term of the bulk [3]. It also relates the full set of equations to the democratic formulation, shows that $\mathrm{O}(1)$ acts as $(-1)^{F_{L}}$, identifies an orientation-reversing symmetry related to the orientifold reflection $I_{9}\Omega$, and derives the equation of motion of the Romans mass from the eleven-form Gauss law. Section 5 describes the global structure: the holonomies of the flat connection are monodromies of the dilaton and of $(-1)^{F_{L}}$, and for nonzero Romans mass they are fixed, classically, by the D8-brane charges; the hypersurface dual to the $\mathrm{O}(1)$ holonomy can end on reflection seven-branes. Branes are treated in the eleven-dimensional bulk only as far as the holonomies require; a general treatment will be given in a forthcoming paper [42]. Section 6 identifies the algebra behind the construction. The bulk fields span the superalgebra of the doubled formalism [43, 44], completed by two brackets that are invisible in ten dimensions, and the bulk term is the Chern–Simons functional built on its invariant pairing. Both brackets enter the Gauss law of degree eleven, and one of them relates the D8-brane tension to those of the D6-brane and the fundamental string [44]. The boundary term is written in the same language, in terms of a linear map on the superalgebra, the twist, whose form is fixed up to three couplings. Topological boundary conditions of the same bulk give dual formulations, and imposing one on some of the fields and the twist on the others gives, for instance, massless type IIA. Finally, the superalgebra is compared with Borcherds superalgebras [45, 46] and tensor hierarchy algebras [47]. Section 7 summarizes the results, compares them with type IIB, and lists the open questions. Appendix A collects our conventions and the Lorentzian form of the action.

## 2 The topological field theory

We work on an eleven-manifold $M_{11}$ with boundary $\partial M_{11}=M_{10}$. The fields are ten differential forms $A_{p}$ on $M_{11}$, one in each degree $p=0,\dots,10$ except five, and the action is $S_{\rm bTFT}=S_{\rm TFT}+S_{\rm b}$, with

$$\displaystyle S_{\rm TFT} \displaystyle=\frac{i}{2}\int_{M_{11}}\Big\{2\,\big(A_{1}\,{\rm d}A_{9}+A_{9}\,{\rm d}A_{1}\big)+A_{3}\,{\rm D}A_{7}+A_{7}\,{\rm D}A_{3}$$

$$\displaystyle\hskip 45.00006pt+\sum_{k=0}^{5}(-1)^{k}\,A_{2k}\big({\rm D}A_{10-2k}-A_{3}A_{8-2k}\big)\Big\}\,,$$

$$\displaystyle S_{\rm b} \displaystyle=\frac{1}{4}\int_{M_{10}}\Big\{4\,A_{1}*A_{1}+A_{9}*A_{9}+A_{3}*A_{3}+A_{7}*A_{7}+\sum_{k=0}^{5}A_{2k}*A_{2k}\Big\}\,,$$

where wedge products are implicit, $A_{-2}\equiv 0$, and

$${\rm D}A_{p}={\rm d}A_{p}-w_{p}\,A_{1}A_{p}$$

is a covariant derivative with respect to the one-form $A_{1}$, with the weights

$$\begin{array}[]{c|cccccccccc}p&0&1&2&3&4&6&7&8&9&10\\ \hline\cr w_{p}&\frac{5}{2}&0&\frac{3}{2}&-1&\frac{1}{2}&-\frac{1}{2}&1&-\frac{3}{2}&0&-\frac{5}{2}\end{array}$$

The bulk term $S_{\rm TFT}$ is polynomial, of first order in derivatives and free of auxiliary fields, and the metric enters only through the boundary term $S_{\rm b}$. In Sec. 4, the boundary values of the $A_{p}$ will become the field strengths of democratic massive type IIA, with $A_{0}$ proportional to the Romans mass and $A_{1}$ to the derivative of the dilaton. We first describe the bulk term, its gauge symmetry and its equations of motion (Sec. 2.1), and then the boundary term and the boundary conditions that it implies (Sec. 2.2).

### 2.1 Bulk action, gauge symmetry and Gauss laws

The bulk term $S_{\rm TFT}$ consists of kinetic terms and cubic interactions. The kinetic terms pair each $A_{p}$ with $A_{10-p}$: in eleven dimensions, a $p$-form and a $(10-p)$-form are canonically conjugate through $\int A_{p}\,{\rm d}A_{10-p}$. We refer to $(A_{p},A_{10-p})$ as a symplectic pair. Since degree five is empty, no field is paired with itself, and the degree-zero field $A_{0}$ is paired with $A_{10}$. Each pair enters in both orders, which agree up to a total derivative; for the even forms, the alternating sign $(-1)^{k}$ compensates the sign produced by the exchange. The interactions are the cubic couplings $A_{3}A_{2k}A_{8-2k}$ of $A_{3}$ to the even forms, and the couplings to $A_{1}$ contained in ${\rm D}$.

The one-form $A_{1}$ is the connection of a local $\mathrm{GL}(1,\mathbb{R})$ symmetry. The gauge group is the product of its identity component and its maximal compact subgroup,

$$\mathrm{GL}(1,\mathbb{R})\cong\mathbb{R}^{+}\times\mathrm{O}(1)\,,\qquad\lambda=\sigma\,e^{\varepsilon_{0}/2}\,,\quad\sigma=\mathrm{sgn}\,\lambda=\pm 1\,,$$

and its one-dimensional real representations are therefore the characters $\lambda\mapsto|\lambda|^{s}\sigma^{\eta}$, with $s\in\mathbb{R}$ and $\eta\in\{0,1\}$ [48]. Accordingly, each field carries two labels: a weight $w_{p}$, which fixes the action of $\mathbb{R}^{+}$, and a parity $\eta_{p}$, which fixes the action of $\mathrm{O}(1)$. A gauge transformation with parameter $\lambda$ acts as

$$A_{1}\to A_{1}+{\rm d}\varepsilon_{0}\,,\qquad A_{p}\to e^{w_{p}\varepsilon_{0}}\,\sigma^{\eta_{p}}A_{p}\quad(p\neq 1)\,,$$

with $e^{w_{p}\varepsilon_{0}}=|\lambda|^{2w_{p}}$ and ${\rm d}\varepsilon_{0}=2\,\lambda^{-1}{\rm d}\lambda$. The factors of two are a matter of normalization, on which we comment below.

Besides (6), the bulk term has higher-form gauge symmetries, with a $(p-1)$-form parameter $\varepsilon_{p-1}$ of weight $w_{p}$ for each $A_{p}$ with $p\geq 2$:

$$\displaystyle\delta A_{3} \displaystyle={\rm D}\varepsilon_{2}\,,$$

$$\displaystyle\delta A_{2k} \displaystyle={\rm D}\varepsilon_{2k-1}+A_{2k-2}\,\varepsilon_{2}-A_{3}\,\varepsilon_{2k-3}\,,\qquad k=0,\dots,5\,,$$

$$\displaystyle\delta A_{7} \displaystyle={\rm D}\varepsilon_{6}+\sum_{k=0}^{3}(-1)^{k}\,A_{2k}\,\varepsilon_{7-2k}\,,$$

$$\displaystyle\delta A_{9} \displaystyle={\rm d}\varepsilon_{8}+\tfrac{1}{2}\big(A_{3}\,\varepsilon_{6}-A_{7}\,\varepsilon_{2}\big)-\tfrac{1}{2}\sum_{k=0}^{4}(-1)^{k}\,w_{2k}\,A_{2k}\,\varepsilon_{9-2k}\,,$$

where ${\rm D}$ acts on $\varepsilon_{p-1}$ with the weight $w_{p}$, $\varepsilon_{q}\equiv 0$ for $q<0$, and $A_{1}$ and $A_{0}$ are invariant. Like (6), they leave $S_{\rm TFT}$ invariant up to boundary terms, and they are reducible, as usual for higher-form gauge fields. Together with the $\mathbb{R}^{+}$ transformations, they are the gauge transformations of a Chern–Simons theory, as we show in Sec. 6.1.

The covariant derivative (3) transforms like $A_{p}$ itself. The bulk term $S_{\rm TFT}$ is therefore invariant, up to a total derivative, if each of its terms is neutral. For the weights, with $w_{1}=0$ for the connection itself, the kinetic terms and the cubic couplings require, respectively,

$$w_{p}+w_{10-p}=0\,,\qquad w_{2k}=w_{2k-2}+w_{3}\,,$$

and the parities must satisfy the same conditions modulo two.

The conditions (8) determine the weights up to an overall constant. We fix it as in (4), so that $w_{p}=\frac{5-p}{2}$ for even $p$. With this choice, the weights of the even forms can be interpreted as Weyl weights, as we discuss in Sec. 2.2. The conditions on the parities have a single nontrivial solution, which we adopt: $\eta_{p}=1$ for the even forms and $\eta_{p}=0$ for the odd ones. The $\mathrm{O}(1)$ part of (6) is then

$$A_{2k+1}\to A_{2k+1}\,,\qquad A_{2k}\to\sigma\,A_{2k}\,,$$

that is, the even forms change sign for $\sigma=-1$. In general, the weights and the parities are independent labels. For this solution, however, $2w_{p}$ is an integer, which is odd precisely when $\eta_{p}=1$. The two labels then combine, and (6) takes the compact form $A_{p}\to\lambda^{2w_{p}}A_{p}$ for $p\neq 1$, which we use below.

Since $\mathrm{O}(1)$ is discrete, it has no gauge field: the sign $\sigma$ is locally constant, and (9) does not shift $A_{1}$. Locally, the theories with gauge groups $\mathrm{GL}(1,\mathbb{R})$ and $\mathbb{R}^{+}$ are therefore the same. They differ globally: gauging $\mathrm{O}(1)$ means allowing the even forms to be glued across patches by the signs (9) (Sec. 5.1). Algebraically, (9) is a $\mathbb{Z}_{2}$ grading that separates the even forms from the odd ones, and it becomes the parity automorphism of the gauge superalgebra in Sec. 6.

The factors of two in (1) and in (6), including the exponent $2w_{p}$, have a common origin, which becomes transparent if $\mathrm{GL}(1,\mathbb{R})$ is regarded as the center of $\mathrm{GL}(2,\mathbb{R})$,

$$\lambda\mapsto g=\lambda\,\mathbf{1}\,,\qquad\det g=\lambda^{2}\,,\qquad\mathrm{tr}\big(g^{-1}{\rm d}g\big)=2\,\lambda^{-1}{\rm d}\lambda\,,$$

where each two is $\mathrm{tr}\mathbf{1}=2$. In terms of $g$, (6) reads

$$A_{1}\to A_{1}+\mathrm{tr}\big(g^{-1}{\rm d}g\big)\,,\qquad A_{p}\to|\det g|^{w_{p}}\sigma^{\eta_{p}}A_{p}\quad(p\neq 1)\,,$$

with $\sigma=\mathrm{sgn}\,\lambda$ as in (5). Thus $A_{1}$ is the connection for $\det g$, and the $w_{p}$ are the corresponding weights. Since $\det g=\lambda^{2}$ is positive, it does not see the sign $\sigma$, which enters separately through the parities, as in the standard description of the characters $|\det|^{s}(\mathrm{sgn}\det)^{\eta}$ of $\mathrm{GL}(n,\mathbb{R})$ [49, 50, 51]. Writing $\mathcal{A}_{p}=A_{p}\,\mathbf{1}$ for $p=1,9$, the first term of (1) is a trace,

$$2\,\big(A_{1}\,{\rm d}A_{9}+A_{9}\,{\rm d}A_{1}\big)=\mathrm{tr}\big(\mathcal{A}_{1}\,{\rm d}\mathcal{A}_{9}+\mathcal{A}_{9}\,{\rm d}\mathcal{A}_{1}\big)\,,$$

and likewise $4A_{1}*A_{1}+A_{9}*A_{9}=\mathrm{tr}\big(2\mathcal{A}_{1}*\mathcal{A}_{1}+\frac{1}{2}\mathcal{A}_{9}*\mathcal{A}_{9}\big)$ in (2). The scalar sector of type IIB [38] consists of the same terms, with $A_{1}$ and $A_{9}$ valued in $\mathfrak{sl}(2,\mathbb{R})$ instead of along the identity of $\mathfrak{gl}(2,\mathbb{R})=\mathfrak{sl}(2,\mathbb{R})\oplus\mathbb{R}\,\mathbf{1}$. We do not pursue this connection here.

The bulk equations of motion are

$$\displaystyle{\rm d}A_{1} \displaystyle=0\,,$$

$$\displaystyle{\rm D}A_{3} \displaystyle=0\,,$$

$$\displaystyle{\rm D}A_{2k}-A_{3}A_{2k-2} \displaystyle=0\,,\qquad k=0,\dots,5\,,$$

$$\displaystyle{\rm D}A_{7}-A_{0}A_{8}+A_{2}A_{6}-\tfrac{1}{2}\,A_{4}A_{4} \displaystyle=0\,,$$

$$\displaystyle 2\,{\rm d}A_{9}+A_{3}A_{7}+\tfrac{5}{2}A_{0}A_{10}-\tfrac{3}{2}A_{2}A_{8}+\tfrac{1}{2}A_{4}A_{6} \displaystyle=0\,.$$

Each line is the equation of motion of the symplectic partner of the field on which the derivative acts. These equations are of first order, contain no metric, and leave no local degrees of freedom: in a Hamiltonian treatment, their spatial components are first-class constraints generating the gauge symmetry, and the remaining components fix the evolution only up to gauge transformations. Following the usual terminology, we call them Gauss laws. The first line states that $A_{1}$ is flat. The last line, the equation of motion of $A_{1}$, is the Gauss law of the $\mathbb{R}^{+}$ symmetry: its source is the $\mathbb{R}^{+}$ current, in which each pair enters with its weight. The line with $k=5$, ${\rm D}A_{10}=A_{3}A_{8}$, which is the equation of motion of $A_{0}$, is an eleven-form, and therefore has no counterpart among the ten-dimensional field equations. We return to it in Secs. 4.4 and 6.3.

The Gauss laws (13) are integrable: applying ${\rm D}$ to them gives identities, by the same conditions (8) that make the action neutral. By Noether’s second theorem, these identities correspond to the gauge symmetries (6) and (7) of $S_{\rm TFT}$, and they guarantee that these transformations map solutions of (13) to solutions.

### 2.2 Boundary term and boundary conditions

We now turn to the boundary. We first rewrite $S_{\rm TFT}$ so as to isolate its boundary part, then derive the boundary conditions implied by $S_{\rm b}$, and finally describe what happens to the gauge symmetry on the boundary.

The bulk term splits into a genuinely bulk part and an explicit boundary part. Within each symplectic pair, the two orderings of the kinetic term differ by an exact form: since $w_{p}+w_{10-p}=0$,

$$A_{p}{\rm D}A_{10-p}=\pm A_{10-p}{\rm D}A_{p}\mp{\rm d}\big(A_{p}A_{10-p}\big)\,,$$

with the upper signs for odd $p$ and the lower signs for even $p$. Bringing every kinetic term to the ordering in which the higher-degree field stands in front, and collecting the cubic terms, one finds $S_{\rm TFT}=S_{\rm BF}+S_{\partial}$, with

$$\displaystyle S_{\rm BF} \displaystyle=i\int_{M_{11}}\Big[2A_{9}\,{\rm d}A_{1}+A_{7}\,{\rm D}A_{3}-A_{10}\,{\rm D}A_{0}+A_{8}\big({\rm D}A_{2}-A_{3}A_{0}\big)$$

$$\displaystyle\hskip 40.00006pt-A_{6}\big({\rm D}A_{4}-A_{3}A_{2}\big)-\tfrac{1}{2}A_{3}A_{4}A_{4}\Big]\,,$$

$$\displaystyle S_{\partial} \displaystyle=-\frac{i}{2}\int_{M_{10}}\Big[2A_{1}A_{9}+A_{3}A_{7}-A_{0}A_{10}+A_{2}A_{8}-A_{4}A_{6}\Big]\,.$$

We call the higher-degree fields $A_{6},\dots,A_{10}$ magnetic and the lower-degree fields $A_{0},\dots,A_{4}$ electric. In $S_{\rm BF}$, the magnetic fields enter linearly and without derivatives. They are Lagrange multipliers, whose equations of motion are the Gauss laws of the electric fields. Besides these constraints, $S_{\rm BF}$ contains only the cubic term $A_{3}A_{4}A_{4}$. The separation relies on the absence of a self-paired field. The boundary term $S_{\partial}$ accounts for the difference between $S_{\rm BF}$ and the symmetric form (1).

The term $S_{\rm b}$ is quadratic and contains no derivatives. It is the most general such term that involves the metric: the Hodge star pairs two forms of the same degree, and there is a single field in each degree, so that only the terms $A_{p}*A_{p}$ can appear, up to coefficients. That $S_{\rm b}$ is quadratic is an assumption: since $A_{0}$ is a zero-form, terms of higher order such as $A_{0}^{2}\,A_{p}*A_{p}$ are compatible with $\mathrm{O}(1)$, but we do not consider them. For the even forms, they are excluded by the Weyl covariance described at the end of this section.

The boundary terms in the variation of $S_{\rm TFT}$ are

$$\begin{split}\delta S_{\rm TFT}\big|_{\partial}&=\int_{M_{10}}\Big[-i\big(A_{1}\delta A_{9}+A_{9}\delta A_{1}\big)-\tfrac{i}{2}\big(A_{3}\delta A_{7}+A_{7}\delta A_{3}\big)\\ &\quad+\tfrac{i}{2}\sum_{k=0}^{5}(-1)^{k}A_{2k}\,\delta A_{10-2k}\Big]\,,\end{split}$$

with opposite signs for the odd and even pairs, since integrating $A_{p}\,{\rm d}\delta A_{10-p}$ by parts produces the boundary term $(-1)^{p}A_{p}\,\delta A_{10-p}$. We add the variation of $S_{\rm b}$ and leave all boundary values free. The variations with respect to the two members of a pair then give the same condition; this follows from $*^{2}=-1$ for the odd pairs, and from $*^{2}=+1$ together with the relative sign $(-1)^{k}$ in (17) for the even pairs. One boundary condition results for each pair,

$$*A_{1}=-\tfrac{i}{2}\,A_{9}\,,\qquad*A_{3}=-i\,A_{7}\,,\qquad*A_{2k}=i\,(-1)^{k}A_{10-2k}\,.$$

These conditions become real in Lorentzian signature.

The two conditions of a pair coincide only if the product of the coefficients of $A_{p}*A_{p}$ and $A_{10-p}*A_{10-p}$ in (2) equals the square of the coefficient of the pair in (1); for $(A_{1},A_{9})$, this is $4\cdot 1=2^{2}$. The coefficients of (2) satisfy this condition, which leaves one free ratio for each of the five pairs. Unlike the bulk term, which is fixed by the gauge algebra (Sec. 6.1), $S_{\rm b}$ is therefore not determined by the construction: the coefficients of (2) are an input, chosen so that the reduction of Sec. 3 gives type IIA supergravity (Sec. 4), where supersymmetry fixes them. In particular, the values $4$ and $1$ give the scalar edge mode a canonically normalized kinetic term.

Of the five free ratios, two can be removed by redefinitions. A constant $\mathbb{R}^{+}$ transformation (6) leaves $S_{\rm TFT}$ invariant and rescales the coefficients of each pair in (2) by $\lambda^{4w_{p}}$ and $\lambda^{-4w_{p}}$, and therefore removes one combination of them. A constant rescaling $g\to\Omega^{2}g$ of the background metric multiplies $A_{p}*A_{p}$ by $\Omega^{10-2p}$, and removes a second, independent combination. The remaining three (four, once an Einstein–Hilbert term fixes the scale of the metric) are physical: they set the kinetic terms of the reduced action relative to its Chern–Simons terms, and the dilaton couplings relative to the kinetic term of the dilaton.

We finally turn to the gauge symmetries on the boundary. The boundary term $S_{\rm b}$ breaks $\mathrm{GL}(1,\mathbb{R})$ to $\mathrm{O}(1)\cong\mathbb{Z}_{2}$, even for constant $\lambda$. On a pair with $w_{p}\neq 0$, a constant $\lambda$ acts as

$$(A_{p},A_{10-p})\to\big(\lambda^{2w_{p}}A_{p},\,\lambda^{-2w_{p}}A_{10-p}\big)\,,$$

which preserves the pairing $A_{p}A_{10-p}$ of the bulk but rescales $A_{p}*A_{p}$ and $A_{10-p}*A_{10-p}$ by inverse factors, unless $\lambda^{4w_{p}}=1$. For real $\lambda$, this leaves only $\lambda=\pm 1$: the $\mathbb{R}^{+}$ factor of (5) is broken, and the $\mathrm{O}(1)$ factor is preserved. The terms of the neutral pair $(A_{1},A_{9})$ are invariant under constant $\lambda$, but $A_{1}*A_{1}$ is not invariant under the local transformations, which shift $A_{1}$. The edge modes associated with $\mathrm{GL}(1,\mathbb{R})$ therefore parametrize the coset $\mathrm{GL}(1,\mathbb{R})/\mathrm{O}(1)\cong\mathbb{R}^{+}$: they consist of a single scalar. Since $\mathrm{O}(1)$ is discrete, the whole of $\mathfrak{gl}(1)$ is a coset direction. This differs from type IIB [38], where the unbroken $\mathrm{SO}(2)$ is continuous: its component of $A_{1}$ remains a connection on the boundary, and the corresponding component of $A_{9}$ must vanish there. Here no such condition arises, and all boundary values are left free.

The breaking of $\mathbb{R}^{+}$ has a different origin for the even and for the odd forms, and this difference explains the choice of weights (4). Under a Weyl rescaling $g\to\lambda^{-2}g$ of the metric of $M_{10}$, the Hodge star acting on $p$-forms is multiplied by $\lambda^{2p-10}$. For an even form, with $2w_{p}=5-p$, this factor compensates exactly the factor $\lambda^{4w_{p}}$ that $A_{p}*A_{p}$ acquires under (6), for local $\lambda$ as well, since $S_{\rm b}$ contains no derivatives. The terms $A_{2k}*A_{2k}$ therefore break $\mathbb{R}^{+}$ only because the metric is a fixed background, and in this sense the weights of the even forms are their Weyl weights. The same property singles out the quadratic terms: a monomial of degree $n$ in the even forms, built with the metric and without derivatives, acquires the factor $\lambda^{5(n-2)}$ under the combined transformation, so that terms such as $A_{0}^{2}\,A_{2k}*A_{2k}$ are not invariant. The terms of the odd forms are not invariant under the combined transformation: they break $\mathbb{R}^{+}$ independently of the metric, and the scalar edge mode is due to them. In type IIA, these properties become the statement that the RR fields couple to the string-frame metric without the dilaton, while the NSNS sector carries the factor $e^{-2\phi}$ (Sec. 4.3).

Under local transformations, the bulk term is not invariant either. Under the gauge transformations (6) and (7), it shifts by a boundary integral,

$$\delta S_{\rm TFT}=\frac{i}{2}\int_{M_{10}}\Big[2A_{9}\,{\rm d}\varepsilon_{0}+2A_{1}\,{\rm d}\varepsilon_{8}+A_{3}\,{\rm d}\varepsilon_{6}+A_{7}\,{\rm d}\varepsilon_{2}-\sum_{k=0}^{4}(-1)^{k}A_{2k}\,{\rm d}\varepsilon_{9-2k}\Big]\,.$$

For $\mathrm{GL}(1,\mathbb{R})$, the BF action (15) is invariant, and the shift comes from the term $A_{1}A_{9}$ of $S_{\partial}$, which contains the connection itself; for a finite transformation it is $2i\int_{M_{10}}A_{9}\,\lambda^{-1}{\rm d}\lambda$. The shift vanishes for closed parameters, in particular for constant $\lambda$ and for $\lambda=-1\in\mathrm{O}(1)$, but not for parameters that vary along $M_{10}$. Nor do the higher-form gauge transformations preserve $S_{\rm b}$, which is not invariant under the shifts $A_{p}\to A_{p}+{\rm D}\varepsilon_{p-1}$. On $M_{10}$, the whole gauge symmetry is thus broken to $\mathrm{O}(1)$. Gauge transformations that act nontrivially on $M_{10}$ are not redundancies of the description: they change the boundary values of the fields, and the corresponding modes become physical edge modes, the boundary Goldstone modes of the broken symmetry. They will turn out to be the fields of type IIA supergravity: the edge mode on $\mathrm{GL}(1,\mathbb{R})/\mathrm{O}(1)$ is the dilaton, and the higher-form gauge parameters of the electric fields become the potentials $B_{2}$, $C_{1}$ and $C_{3}$ (Secs. 3.3 and 4.3). Their dynamics is supplied by the boundary terms $S_{\partial}$ and $S_{\rm b}$ (Sec. 3).

## 3 Boundary reduction

We now reduce our action to the boundary. We start from the BF form (15)–(16) of the bulk term, in which the magnetic fields are Lagrange multipliers. We eliminate them, in the bulk and on the boundary (Sec. 3.1), and then solve the constraints that they impose (Sec. 3.2). The integration data of the solution are the fields of the boundary theory, and we relate them to the gauge symmetries of the bulk (Sec. 3.3).

### 3.1 Eliminating the magnetic fields

The magnetic fields enter $S_{\rm bTFT}=S_{\rm BF}+S_{\partial}+S_{\rm b}$ algebraically: linearly in the bulk, through (15), and on the boundary linearly through (16) and quadratically through $S_{\rm b}$. They can therefore be eliminated exactly by their own equations of motion. In the bulk, these are the Gauss laws of the electric fields,

$${\rm d}A_{1}=0\,,\qquad{\rm D}A_{3}=0\,,\qquad{\rm D}A_{0}=0\,,\qquad{\rm D}A_{2}=A_{3}A_{0}\,,\qquad{\rm D}A_{4}=A_{3}A_{2}\,,$$

on which $S_{\rm BF}$ reduces to its last term. On the boundary, they are the boundary conditions (18), which we solve for the magnetic fields,

$$A_{9}=2i*A_{1}\,,\qquad A_{7}=i*A_{3}\,,\qquad A_{10-2k}=-i(-1)^{k}*A_{2k}\,.$$

Substituting (22) into (16) turns every term of $S_{\partial}$ into a positive kinetic term,

$$S_{\partial}\big|_{\eqref{eq:magnetic}}=\int_{M_{10}}\Big[2A_{1}*A_{1}+\tfrac{1}{2}A_{3}*A_{3}+\tfrac{1}{2}\sum_{k=0}^{2}A_{2k}*A_{2k}\Big]\,,$$

while $S_{\rm b}$ vanishes: on (22), $A_{9}*A_{9}=-4A_{1}*A_{1}$ cancels $4A_{1}*A_{1}$, and likewise within each of the other pairs. The total action therefore becomes

$$S_{\rm bTFT}=\int_{M_{10}}\Big[2\,A_{1}*A_{1}+\tfrac{1}{2}\,A_{3}*A_{3}+\tfrac{1}{2}\sum_{k=0}^{2}A_{2k}*A_{2k}\Big]-\tfrac{i}{2}\int_{M_{11}}A_{3}A_{4}A_{4}\,,$$

with the electric fields subject to (21). All kinetic terms come from the boundary term $S_{\partial}$ of $S_{\rm TFT}$, and the role of $S_{\rm b}$ is only to select the boundary conditions (18). The metric nevertheless enters (24) in the standard way. Since $S_{\rm b}$ is the only metric-dependent term of $S_{\rm bTFT}$, and $S_{\rm bTFT}$ is stationary with respect to the magnetic fields on (22), the variation of $S_{\rm b}$ with respect to the metric, evaluated on (18), equals that of (24): the energy–momentum tensor of our action is that of the reduced action.

Equation (24) is the central result of the reduction. The magnetic fields have been eliminated exactly, through their own equations of motion, and no equation has been imposed on the electric fields or on the dilaton. Equation (24) is therefore an off-shell action for the electric fields alone, subject to the constraints (21). Its kinetic terms live on $M_{10}$, and its only bulk term is the cubic term, which becomes the Chern–Simons terms on $M_{10}$ (Sec. 4.1). In this sense, the dilaton and form-field sector of massive type IIA is entirely an edge mode of the topological theory on $M_{11}$. That type IIB string theory could be an edge mode of a topological theory in higher dimensions, with a bulk in $10+2$ dimensions, was conjectured in Ref. [23]; we compare with the eleven-dimensional bulk of type IIB [38] in Sec. 7.

### 3.2 Solving the constraints

From the point of view of the bulk theory, the constraints (21) are differential equations for the electric fields. We solve them locally, in two steps. First, the flatness of $A_{1}$ is solved by a function ${\cal V}$ with values in $\mathbb{R}^{+}$, the identity component of the gauge group $\mathrm{GL}(1,\mathbb{R})$, just as the flatness of the $\mathrm{SL}(2,\mathbb{R})$ connection is solved by an $\mathrm{SL}(2,\mathbb{R})$-valued function in type IIB [38]. We then write each of the other electric fields as a power of ${\cal V}$, fixed by its weight, times a new form,

$$A_{1}={\cal V}^{-1}{\rm d}{\cal V}\,,\qquad A_{3}={\cal V}^{-1}H_{3}\,,\qquad A_{2k}={\cal V}^{\frac{5-2k}{2}}F_{2k}\,.$$

Since ${\rm D}\big({\cal V}^{w}F\big)={\cal V}^{w}{\rm d}F$ for a form of weight $w$, the constraints (21) become equations for the new forms alone,

$${\rm d}H_{3}=0\,,\qquad{\rm d}F_{0}=0\,,\qquad{\rm d}F_{2}=H_{3}F_{0}\,,\qquad{\rm d}F_{4}=H_{3}F_{2}\,.$$

Second, these equations are solved locally by integration, which introduces a two-form $B_{2}$, a one-form $C_{1}$, a three-form $C_{3}$ and a constant $m$,

$$H_{3}={\rm d}B_{2}\,,\qquad F_{0}=m\,,\qquad F_{2}={\rm d}C_{1}+m\,B_{2}\,,\qquad F_{4}={\rm d}C_{3}-H_{3}\,C_{1}+\tfrac{m}{2}\,B_{2}^{2}\,.$$

In terms of the polyforms $F=F_{0}+F_{2}+F_{4}$ and $C=C_{1}+C_{3}$, the solution reads

$$F={\rm d}_{H}C+m\,e^{B_{2}}\,,\qquad{\rm d}_{H}={\rm d}-H_{3}\,,$$

where only the components of degree up to four are kept on the right-hand side; it solves ${\rm d}_{H}F=0$, the polyform version of (26). The constant $m$ arises from ${\rm d}F_{0}=0$, that is, from ${\rm D}A_{0}=0$, the equation of motion of $A_{10}$.

The reduced action (24) is thus a functional of ${\cal V}$, of $B_{2}$, $C_{1}$ and $C_{3}$, and of $m$. The notation anticipates the interpretation of Sec. 4.1, where $H_{3}$ and $F_{2k}$ become the field strengths of massive type IIA. Here, (26) are simply the Gauss laws of the electric fields, and (27) is their local solution.

### 3.3 The integration data as gauge parameters

The solution (25), (27) is not unique, and the ambiguity has a simple origin. Apart from $m$, the integration data are parameters of gauge transformations. They can be removed locally in the bulk, and become physical only on the boundary, where the gauge symmetry is broken (Sec. 2.2). The constant $m$ is not of this kind, since a zero-form has no gauge parameter. It is the covariantly constant mode of $A_{0}$, and a variable of the theory like the other fields; we derive its equation of motion in Sec. 4.4.

For ${\cal V}$, the gauge transformation is the $\mathbb{R}^{+}$ part of (6), which acts as ${\cal V}\to\lambda^{2}\,{\cal V}$ at fixed $H_{3}$ and $F_{2k}$. The $\mathrm{O}(1)$ part does not act on ${\cal V}$; it changes the sign of the forms $F_{2k}$. In the Weyl language of Sec. 2.2, the connection $A_{1}$ plays the role of the dilatation gauge field of conformal gravity [52]. Here, it is abelian and flat, that is, Weyl-integrable [53], and ${\cal V}$ is the Stückelberg mode of the dilatation. The Liouville field arises in the same way from the dilatation component of the $\mathfrak{so}(2,2)$ connection of three-dimensional gravity [54]. There, the dilatation connection is not flat, and the Liouville mode is extracted with a Dirichlet condition compensated by the special conformal component. Here, no such component exists, and ${\cal V}$ acquires its kinetic term $2A_{1}*A_{1}$ in (24) from the boundary term $S_{\partial}$.

For $B_{2}$, $C_{1}$ and $C_{3}$, the gauge transformations are those of the electric fields that preserve the Gauss laws (21),

$$\delta A_{3}={\rm D}\varepsilon_{2}\,,\qquad\delta A_{2}={\rm D}\varepsilon_{1}+\varepsilon_{2}A_{0}\,,\qquad\delta A_{4}={\rm D}\varepsilon_{3}+\varepsilon_{2}A_{2}-A_{3}\,\varepsilon_{1}\,,$$

where the parameter $\varepsilon_{p-1}$ is a $(p-1)$-form with the weight of $A_{p}$. They are the electric part of (7). Writing $\varepsilon_{p-1}={\cal V}^{w_{p}}\lambda_{p-1}$, they act on the solution as shifts of the integration data,

$$\delta B_{2}=\lambda_{2}\,,\qquad\delta C_{1}=\lambda_{1}\,,\qquad\delta C_{3}=\lambda_{3}+\lambda_{2}\,C_{1}\,.$$

The parameters of (29) are themselves defined only up to

$$\varepsilon_{2}\to\varepsilon_{2}+{\rm D}\xi_{1}\,,\qquad\varepsilon_{1}\to\varepsilon_{1}+{\rm D}\xi_{0}-\xi_{1}A_{0}\,,\qquad\varepsilon_{3}\to\varepsilon_{3}+{\rm D}\xi_{2}-\xi_{1}A_{2}-A_{3}\,\xi_{0}\,,$$

where $\xi_{p-2}$ is a $(p-2)$-form with the weight of $A_{p}$. By the Gauss laws (21), this change of the parameters does not affect (29). Such gauge-for-gauge transformations do not act on the fields $A_{p}$, but through (30) they act on the integration data. We return to them in Sec. 4.1.

## 4 Massive type IIA and the Romans mass

We now show that the result of Sec. 3 is massive type IIA supergravity. We first evaluate the reduced action and find Romans’ action (Sec. 4.1). We then keep the magnetic fields and recover the democratic formulation (Sec. 4.2). Next, we identify the symmetries of our action in type IIA (Sec. 4.3). Finally, we show that the Romans mass is varied, and derive its equation of motion (Sec. 4.4).

### 4.1 The reduced action is Romans’ action

The reduced action (24) is the sum of a boundary integral and a bulk integral. We evaluate them in turn on the solution (25), (27), and parametrize the positive function ${\cal V}$ as ${\cal V}=e^{\phi/2}$.

For the boundary integral, (25) becomes

$$A_{1}=\tfrac{1}{2}\,{\rm d}\phi\,,\qquad A_{3}=e^{-\frac{1}{2}\phi}H_{3}\,,\qquad A_{2k}=e^{\frac{5-2k}{4}\phi}F_{2k}\,,$$

so that

$$\displaystyle\int_{M_{10}}\Big[2\,A_{1}*A_{1}+\tfrac{1}{2}\,A_{3}*A_{3}+\tfrac{1}{2}\sum_{k=0}^{2}A_{2k}*A_{2k}\Big]$$

$$\displaystyle\qquad=\int_{M_{10}}\Big[\tfrac{1}{2}\,{\rm d}\phi*{\rm d}\phi+\tfrac{1}{2}\,e^{-\phi}H_{3}*H_{3}+\tfrac{1}{2}\sum_{k=0}^{2}e^{\frac{5-2k}{2}\phi}F_{2k}*F_{2k}\Big]\,.$$

The function $\phi$ acquires a canonical kinetic term, and each weight becomes an exponent: a field of weight $w_{p}$ couples to $\phi$ through $e^{w_{p}\phi}$.

For the bulk integral, the cubic term is neutral, so that ${\cal V}$ drops out of it: $A_{3}A_{4}A_{4}=H_{3}F_{4}F_{4}$. On (27), this eleven-form is exact,

$$H_{3}F_{4}F_{4}={\rm d}\Big[B_{2}\,{\rm d}C_{3}\,{\rm d}C_{3}+\tfrac{m}{3}\,B_{2}^{3}\,{\rm d}C_{3}+\tfrac{m^{2}}{20}\,B_{2}^{5}\Big]\,.$$

Indeed, $H_{3}H_{3}=0$ removes every term that contains $C_{1}$, and ${\rm d}(B_{2}^{n})=nH_{3}B_{2}^{n-1}$ for the even form $B_{2}$. By Stokes’ theorem, the bulk integral therefore reduces to an integral over $M_{10}$.

Adding the two contributions, the reduced action is

$$\displaystyle S_{\rm bTFT}\big|_{\eqref{eq:HFsol}} \displaystyle=\int_{M_{10}}\Big[\tfrac{1}{2}\,{\rm d}\phi*{\rm d}\phi+\tfrac{1}{2}\,e^{-\phi}H_{3}*H_{3}+\tfrac{1}{2}\sum_{k=0}^{2}e^{\frac{5-2k}{2}\phi}F_{2k}*F_{2k}\Big]$$

$$\displaystyle\quad-\tfrac{i}{2}\int_{M_{10}}\Big[B_{2}\,{\rm d}C_{3}\,{\rm d}C_{3}+\tfrac{m}{3}\,B_{2}^{3}\,{\rm d}C_{3}+\tfrac{m^{2}}{20}\,B_{2}^{5}\Big],$$

with the field strengths (27). This is the dilaton and form-field sector of the bosonic action of massive type IIA supergravity [1] in the Einstein frame, that is, Romans’ action without the Einstein–Hilbert term, the metric being a background here. The function $\phi$ is the dilaton, the forms $B_{2}$, $C_{1}$ and $C_{3}$ are the gauge potentials, and the constant $m$ is the Romans mass, which is here a variable of the action (Sec. 4.4).

The reduction thus reproduces this sector of Romans’ action off shell, and each of its terms has a definite origin in our action. The kinetic terms come from the boundary term $S_{\partial}$ of $S_{\rm TFT}$, with the dilaton couplings fixed by the weights. Their ratios, $\frac{5}{2}:\frac{3}{2}:\frac{1}{2}:-1$ for $F_{0}$, $F_{2}$, $F_{4}$ and $H_{3}$, follow from the conditions (8) and do not depend on the coefficients of $S_{\rm b}$. The $k=0$ term of the sum is the Romans potential $\frac{1}{2}m^{2}e^{5\phi/2}$. The Stückelberg couplings $m\,B_{2}$ and $\frac{m}{2}B_{2}^{2}$ of the field strengths (27) come from the sources $A_{3}A_{2k-2}$ in the Gauss laws (21). The Chern–Simons terms, with the relative coefficients $1:\frac{m}{3}:\frac{m^{2}}{20}$, come from the single term of $S_{\rm BF}$ that contains no multiplier. That they descend from the eleven-form $H_{3}F_{4}F_{4}$ was observed in Ref. [3]; here, this eleven-form is a term of the bulk action.

The gauge symmetries of this action also originate in the bulk. The gauge transformations (29) are broken on the boundary, where they shift the potentials. The gauge-for-gauge transformations (31), in contrast, do not act on the fields $A_{p}$, and therefore remain symmetries of the reduced action (24). For $\xi_{1}={\cal V}^{-1}\Lambda_{1}$ and $\xi_{0}=\xi_{2}=0$, they act on the potentials through (30) as

$$\delta B_{2}={\rm d}\Lambda_{1}\,,\qquad\delta C_{1}=-m\,\Lambda_{1}\,,\qquad\delta C_{3}=-m\,B_{2}\,\Lambda_{1}\,,$$

up to an exact term ${\rm d}(\Lambda_{1}C_{1})$ in $\delta C_{3}$. The field strengths (27) are invariant, and the integrand of the Chern–Simons terms changes by the exact form ${\rm d}\big[\Lambda_{1}\,{\rm d}C_{3}\,{\rm d}C_{3}-m\,B_{2}^{2}\,\Lambda_{1}\,{\rm d}C_{3}-\tfrac{m^{2}}{12}\,B_{2}^{4}\,\Lambda_{1}\big]$. This is the Stückelberg symmetry of massive type IIA, by which the two-form absorbs the one-form and becomes massive. The shift of $C_{1}$ by $-m\,\Lambda_{1}$ is the term $-\xi_{1}A_{0}$ of (31), which reflects the source $A_{3}A_{0}$ in the Gauss law of $A_{2}$. The ordinary gauge transformations of the RR potentials, $\delta C_{1}={\rm d}\Lambda_{0}$ with $\delta C_{3}=-H_{3}\Lambda_{0}$, and $\delta C_{3}={\rm d}\Lambda_{2}$, arise in the same way, from $\xi_{0}={\cal V}^{3/2}\Lambda_{0}$ and $\xi_{2}={\cal V}^{1/2}\Lambda_{2}$.

The $B_{2}^{5}$ term deserves a comment, since it exists only because the reduction keeps the electric fields. In $S_{\rm TFT}$, the field $A_{3}$ multiplies the full source of $A_{7}$ in (13),

$$A_{0}A_{8}-A_{2}A_{6}+\tfrac{1}{2}\,A_{4}A_{4}\,,$$

and not only its last term. If the Gauss laws of $A_{6}$ and $A_{8}$ were solved in the same way as those of the electric fields, so that (28) held in all degrees, the terms without $C$, $A_{2k}={\cal V}^{w_{2k}}\,m\,B_{2}^{k}/k!$, would cancel in (37),

$$m^{2}B_{2}^{4}\,\Big(\frac{1}{0!\,4!}-\frac{1}{1!\,3!}+\frac{1}{2}\,\frac{1}{2!\,2!}\Big)=0\,,$$

since the Mukai pairing of $e^{B_{2}}$ with itself vanishes (Sec. 6.1), and no $B_{2}^{5}$ term would arise. In the reduction of Sec. 3, however, $A_{6}$ and $A_{8}$ are Lagrange multipliers, and the terms that contain them vanish on the constraints (21). Only the last term of (37) remains in (24), and the part $\frac{m}{2}B_{2}^{2}$ of $F_{4}$ contributes $H_{3}\,\big(\tfrac{m}{2}\,B_{2}^{2}\big)^{2}={\rm d}\big[\tfrac{m^{2}}{20}\,B_{2}^{5}\big]$ to (34).

More generally, our action itself contains no Chern–Simons terms. They are the form that the invariant cubic term takes on the boundary once the electric fields are kept and the magnetic ones eliminated. This is the counterpart, in our action, of the absence of Chern–Simons terms in the democratic pseudo-action of type II supergravity [5], where they appear only once the dual field strengths are eliminated. The bulk form is also the more general one. The descent (34) uses the potentials $B_{2}$ and $C_{3}$, and is therefore local. When $H_{3}$ or $F_{4}$ has a nontrivial period, the potentials exist only in patches, and the integrand of the Chern–Simons terms of (35) is not a globally defined ten-form. The bulk integral of $A_{3}A_{4}A_{4}$ in (24), which involves only the field strengths, then provides their definition, as for any Chern–Simons term defined through a bounding manifold. This requires the field strengths to extend from $M_{10}$ over $M_{11}$, and the result may depend on the extension; this dependence belongs to the quantum definition of the theory (Sec. 7).

### 4.2 The democratic formulation

The reduction eliminated the magnetic fields. We now keep them, and show that the full set of equations of our action, the Gauss laws (13) and the boundary conditions (18), is the democratic formulation of massive type IIA.

When all the Gauss laws are imposed, and not only those of the electric fields, the solution (25) extends to all fields,

$$A_{1}={\cal V}^{-1}{\rm d}{\cal V}\,,\qquad A_{p}={\cal V}^{w_{p}}F_{p}\,,\qquad A_{9}=F_{9}\,,$$

for $p\neq 1,9$, with $F_{3}=H_{3}$ and $F_{7}=H_{7}$. Each term of the Gauss laws (13) is neutral, so that ${\cal V}$ drops out. The first line, ${\rm d}A_{1}=0$, holds identically on (39), and the others become, line by line,

$$\displaystyle{\rm d}H_{3} \displaystyle=0,$$

$$\displaystyle{\rm d}F_{2k}-H_{3}\,F_{2k-2} \displaystyle=0,\qquad k=0,\dots,5,$$

$$\displaystyle{\rm d}H_{7}-F_{0}F_{8}+F_{2}F_{6}-\tfrac{1}{2}\,F_{4}F_{4} \displaystyle=0,$$

$$\displaystyle 2\,{\rm d}F_{9}+H_{3}H_{7}+\tfrac{5}{2}\,F_{0}F_{10}-\tfrac{3}{2}\,F_{2}F_{8}+\tfrac{1}{2}\,F_{4}F_{6} \displaystyle=0,$$

with $F_{-2}\equiv 0$. Similarly, with ${\cal V}=e^{\phi/2}$, the boundary conditions (18) become

$$*{\rm d}\phi=-i\,F_{9}\,,\qquad e^{-\phi}*H_{3}=-i\,H_{7}\,,\qquad e^{\frac{5-2k}{2}\phi}*F_{2k}=i\,(-1)^{k}F_{10-2k}\,.$$

For instance, the condition $*A_{3}=-i\,A_{7}$ reads $e^{-\frac{1}{2}\phi}*H_{3}=-i\,e^{\frac{1}{2}\phi}H_{7}$.

These are the equations of democratic type IIA supergravity [5]. There, (41) are the duality relations, which define the dual field strengths $F_{6}$, $F_{8}$, $F_{10}$, $H_{7}$ and $F_{9}$, and they turn the field equations of (35) into the Bianchi identities (40). In the second line of (40), the cases $k\leq 2$ are the identities (26) solved by (27), the cases $k=3,4$ are the equations of motion of $C_{3}$ and $C_{1}$, and the case $k=5$ is an eleven-form, whose content is global (Sec. 4.4). The third and the last lines are the equations of motion of $B_{2}$ and $\phi$. The boundary values of the bulk fields are thus the dilaton-dressed field strengths of democratic massive type IIA, and the symplectic pairs $(A_{p},A_{10-p})$ are its duality pairs [5, 55]. The correspondence is summarized in Table 1.

Table 1: Our action and massive type IIA supergravity.

| our action | massive type IIA |
|---|---|
| $A_{0}$, $A_{2}$, $A_{4}$, $A_{6}$, $A_{8}$, $A_{10}$ | RR field strengths $F_{0},\dots,F_{10}$, dressed by ${\cal V}^{w_{p}}$ |
| $A_{3}$, $A_{7}$ | NSNS field strengths $H_{3}$, $H_{7}$, dressed by ${\cal V}^{w_{p}}$ |
| $A_{1}$, $A_{9}$ | $\frac{1}{2}{\rm d}\phi$ and the dual $F_{9}$ |
| weights $w_{p}$ | dilaton couplings, $A_{p}*A_{p}=e^{w_{p}\phi}F_{p}*F_{p}$ |
| symplectic pairs $(A_{p},A_{10-p})$ | duality pairs; $(A_{0},A_{10})$: Romans mass and $F_{10}$ |
| Gauss laws (13) | Bianchi identities (40) |
| electric, solved in Sec. 3.2 | identities, solved by $B_{2}$, $C_{1}$, $C_{3}$ and $m$ |
| magnetic | field equations of (35) |
| Gauss law of $\mathbb{R}^{+}$ | dilaton equation; $\frac{5}{2}A_{0}A_{10}$: Romans potential |
| Gauss law of degree eleven | equation of motion of $m$, (49) |
| boundary conditions (18) | duality relations (41) |
| cubic coupling $A_{3}A_{2k}A_{8-2k}$ | Stückelberg couplings and Chern–Simons terms |
| $\mathbb{R}^{+}\subset\mathrm{GL}(1,\mathbb{R})$, broken by $S_{\rm b}$ | rigid shift of the dilaton at fixed Einstein metric |
| $\mathrm{O}(1)\subset\mathrm{GL}(1,\mathbb{R})$, preserved by $S_{\rm b}$ | $(-1)^{F_{L}}$ |
| edge modes on $\mathrm{GL}(1,\mathbb{R})/\mathrm{O}(1)$ | dilaton |

The two sides differ in the status of two equations. The flatness of $A_{1}$ and the constancy of $A_{0}$ are Gauss laws of our action, the equations of motion of $A_{9}$ and $A_{10}$. In supergravity they are identities, since $\phi$ is a scalar and $m$ a parameter: the value of $m$ must be fixed before the action (35) is written, and a D8-brane, across which $m$ jumps, separates regions described by different actions. The formulations with a nine-form potential [3, 5, 6] avoid this. The reduction of Sec. 3 keeps $A_{0}$, so that $m$ enters the reduced action as a constant. Keeping $A_{10}$ instead, whose Gauss law ${\rm D}A_{10}=A_{3}A_{8}$ is solved by a nine-form potential, should lead to these formulations, in which the mass is a field and D8-branes are electric sources. The eleven-form Gauss law would then be solved explicitly, and the condition (47) would hold identically, since $(e^{-B_{2}}F)_{10}$ would be exact. That a mass parameter and a top-form field strength are canonically conjugate is well known [56, 3]; here, the two descriptions would be two reductions of the same bulk (Sec. 6.2). With $A_{0}$ kept, there is a further difference, of a global nature: $m$, although constant, is varied. We derive its equation of motion in Sec. 4.4, after comparing the symmetries.

Other reductions are possible as well. As for type IIB [38], one may single out a time direction and reduce in Hamiltonian form, which leads to a duality-symmetric action that is not manifestly Lorentz invariant, of the type of Refs. [15, 16]. A covariant reduction, along the lines of Ref. [24], leads instead to a democratic action with auxiliary fields, of the form of Ref. [8], and eliminating the auxiliary fields gives an action of PST type, which for massive type IIA was constructed in Ref. [6]; its relation to the superalgebra of the doubled formalism was discussed, in the massless case, in Ref. [57]. Neither these reductions nor the one keeping $A_{10}$ is carried out here.

In type IIA string theory, the Bianchi identity of $H_{7}$, the third line of (40), receives a further term $X_{8}=\frac{1}{192}\big(p_{1}^{2}-4\,p_{2}\big)$, built from the Pontryagin forms of the metric. It comes from the one-loop coupling $B_{2}\wedge X_{8}$ [40, 41], which cancels by inflow the anomaly of the NS5-brane world-volume. In the eleven-dimensional action of Ref. [30], where no dilaton scaling is gauged, it is added as a term $H_{3}\wedge X_{8}$, with $X_{8}$ a prescribed eight-form. In our action, the corresponding term $A_{3}\wedge X_{8}$ cannot simply be added: since $X_{8}$ carries no weight, the term is not neutral, and it would break the $\mathbb{R}^{+}$ gauge symmetry and with it the integrability of the Gauss laws. This is consistent with the origin of the coupling: the $\mathbb{R}^{+}$ scaling is a symmetry of the classical two-derivative theory, and the one-loop term breaks it, as does the quantization of the fluxes (Sec. 7). The $\mathrm{O}(1)$ symmetry is preserved, since $A_{3}$ has no parity. Including the term would therefore require a mechanism that breaks $\mathbb{R}^{+}$ to $\mathrm{O}(1)$, as well as the metric in the bulk, since $X_{8}$ is built from the curvature, whereas here the metric is a fixed background that enters only through the boundary term. We leave this, together with the world-volume theory of the NS5-brane, for future work.

### 4.3 Symmetries

We now compare the symmetries. As anticipated in Sec. 2.2, the gauge directions broken on the boundary have become fields of type IIA: the edge mode on $\mathrm{GL}(1,\mathbb{R})/\mathrm{O}(1)$ is the dilaton, and the higher-form gauge parameters of the electric fields are the potentials $B_{2}$, $C_{1}$ and $C_{3}$ (Sec. 3.3). What remains to compare is the rigid part. In our action, $\mathrm{GL}(1,\mathbb{R})\cong\mathbb{R}^{+}\times\mathrm{O}(1)$ is a gauge symmetry, which the boundary term breaks to $\mathrm{O}(1)$. In type IIA, the same group acts by rigid transformations. Type IIA supergravity has two rigid scaling symmetries [58]: one leaves the action invariant and shifts the dilaton at fixed Einstein metric, and the other rescales both the metric and the action. Since the Einstein metric is a background here, only the former is relevant. Together with a sign, it acts, for a constant $\lambda_{0}\in\mathrm{GL}(1,\mathbb{R})$, as

$${\cal V}\to\lambda_{0}^{2}\,{\cal V}\,,\qquad F_{p}\to\lambda_{0}^{-2w_{p}}F_{p}\,.$$

We discuss the two factors of $\mathrm{GL}(1,\mathbb{R})$ in turn.

For $\lambda_{0}>0$, (42) is the shift $\phi\to\phi+4\log\lambda_{0}$ of the dilaton, accompanied by a rescaling of the field strengths. In the massive theory, this rescaling includes the mass, $m\to\lambda_{0}^{-5}\,m$, so that (42) relates theories with different values of $m$. The transformation leaves every $A_{p}={\cal V}^{w_{p}}F_{p}$ invariant: in our action, it does not act on the fields at all. The $\mathbb{R}^{+}$ gauge transformations (6) are different. They act on ${\cal V}$ at fixed $F_{p}$, and they are broken on the boundary, where ${\cal V}=e^{\phi/2}$ becomes the dilaton, the edge mode on $\mathrm{GL}(1,\mathbb{R})/\mathrm{O}(1)\cong\mathbb{R}^{+}$. Since ${\cal V}$ enters only through the solution (25), and neither $S_{\rm bTFT}$ nor its equations of motion refer to it, our action does not distinguish type IIA configurations related by (42), as in type IIB [38]. Classically, the asymptotic value of the dilaton is therefore not a parameter of our action, and only the invariant combination $A_{0}=e^{5\phi/4}m$ is.

The Weyl interpretation of Sec. 2.2 becomes transparent in the string frame. Let $g$ be the Einstein-frame metric used so far, and $g_{S}={\cal V}\,g=e^{\phi/2}g$ the string-frame metric. On $p$-forms, the two Hodge stars are related by $*_{S}={\cal V}^{5-p}*$, so that

$$A_{2k}*A_{2k}=F_{2k}*_{S}F_{2k}\,,\qquad A_{3}*A_{3}=e^{-2\phi}\,H_{3}*_{S}H_{3}\,.$$

The RR fields thus depend on ${\cal V}$ and $g$ only through $g_{S}$: in the string frame, their kinetic terms carry no dilaton. This is the meaning of their Weyl weights, since $g_{S}$ is invariant under the gauge transformation ${\cal V}\to\lambda^{2}\,{\cal V}$ combined with the Weyl rescaling $g\to\lambda^{-2}g$. The NSNS field strength carries in addition the factor $e^{-2\phi}={\cal V}^{-4}$, which is why the weights of $A_{3}$ and $A_{7}$ differ from Weyl weights by $\mp 2$. Conversely, the Einstein-frame metric $g={\cal V}^{-1}g_{S}$ is invariant under the rigid transformation (42), under which $g_{S}\to\lambda_{0}^{2}\,g_{S}$, which is why it can be held fixed.

For $\lambda_{0}=-1$, (42) leaves $\phi$ and $H_{3}$ invariant and changes the sign of the even forms $F_{2k}$, which are the RR field strengths. In our action, this is the $\mathrm{O}(1)$ transformation (9), which the boundary term preserves. In type IIA, it is the action of $(-1)^{F_{L}}$ on the bosonic fields [59, 60]. In the type II string, $F_{L}$ is the spacetime fermion number of the left-moving sector of the worldsheet, so that $(-1)^{F_{L}}$ acts as $-1$ on the states whose left-moving part is in the Ramond sector: the NSNS fields are even and the RR fields are odd. It is a symmetry of perturbative type II string theory and of the supergravity actions, in which the RR fields enter in pairs. In our action, this is the condition on the parities of Sec. 2.1, that every term of $S_{\rm bTFT}$ contains an even number of even forms. The $\mathrm{O}(1)$ factor of $\mathrm{GL}(1,\mathbb{R})$ is thus generated by $(-1)^{F_{L}}$. On the bosonic fields, $(-1)^{F_{L}}$ and $(-1)^{F_{R}}$ act in the same way, since they differ by $(-1)^{F}$; without fermions, the label $F_{L}$ is a convention. In M-theory, this element is the reflection of the eleventh circle accompanied by $C_{3}\to-C_{3}$, under which $C_{3}$ and the Kaluza–Klein vector $C_{1}$ are odd while $B_{2}$ and the dilaton are even [61, 62].

Three properties of $(-1)^{F_{L}}$ will be used below. First, it reverses all RR charges, and thus exchanges D-branes with anti-D-branes. Second, it reverses the Romans mass, $m\to-m$. In Romans’ supergravity, where $m$ is a parameter, it is therefore not a symmetry at fixed $m\neq 0$, but maps the theory with mass $m$ to the theory with mass $-m$. In our action, $m$ is instead the integration constant of $A_{0}$, which is varied (Sec. 4.4), so that both signs of $m$ occur in a single action, and $(-1)^{F_{L}}$ is a symmetry of it: the constant transformation $\lambda=-1$ of the residual $\mathrm{O}(1)$ gauge symmetry, which maps a configuration with mass $m$ to one with mass $-m$ and all RR fields reversed. Third, beyond this constant transformation, gauging $\mathrm{O}(1)$ allows the fields on $M_{10}$ to be glued by $(-1)^{F_{L}}$ across patches (Sec. 5.1); this differs from the worldsheet orbifold by $(-1)^{F_{L}}$, which maps type IIA to type IIB string theory [59, 60].

The action has one further discrete symmetry when the background admits a reflection. Let $I$ be an involution of $M_{11}$ that reverses the orientation and restricts to an isometry of the metric on $M_{10}$, such as $I_{9}:x^{9}\to-x^{9}$. Then

$$\tau:\ A_{p}\mapsto s_{p}\,I^{*}A_{p}\,,\qquad s_{3}=s_{9}=-1\,,\quad s_{2k}=(-1)^{k}\,,\quad s_{1}=s_{7}=1\,,$$

is a symmetry of $S_{\rm bTFT}$. The signs $s_{p}$ change the sign of every term of $S_{\rm TFT}$, as one checks term by term, and leave $S_{\rm b}$ invariant; the pull-back by $I$ does the same, since $S_{\rm TFT}$ is the integral of a differential form, whereas $S_{\rm b}$ is built with the Hodge star. Neither is a symmetry by itself, but their combination is, and it preserves the boundary conditions (18) for the same reason. Unlike $\mathrm{O}(1)$, which is a gauge symmetry on any $M_{11}$, $\tau$ is a symmetry only of backgrounds that admit such an $I$, as parity is in a field theory.

Since the signs $s_{p}$ commute with $\mathrm{GL}(1,\mathbb{R})$, $\tau$, which generates an orientation-reversing $\mathbb{Z}_{2}$, and $\mathrm{O}(1)=\{+1,-1\}$ generate a group $\mathbb{Z}_{2}\times\mathbb{Z}_{2}=\{\pm 1,\pm\tau\}$. Only its orientation-preserving subgroup $\mathrm{O}(1)$ is gauged in our action. In type IIA string theory, where $-1\in\mathrm{O}(1)$ is $(-1)^{F_{L}}$, and with $I=I_{9}$, the symmetry $-\tau$ changes the sign of $H_{3}$, $F_{0}$ and $F_{4}$, on top of the pull-back, and preserves $F_{2}$: it is the orientifold symmetry $I_{9}\Omega$ [5], with the worldsheet parity $\Omega$; this symmetry defines the O8-planes of type I^(′) [63]. Then $\tau$ itself is $I_{9}\Omega(-1)^{F_{L}}$, under which $F_{0}$ is even (Sec. 5.3).

Finally, the normalizations of the kinetic terms in (33) relative to one another and to the Chern–Simons terms, which follow from the coefficients of (2) and are not fixed by the bulk (Sec. 2.2), are those which supersymmetry determines in type IIA.

### 4.4 The equation of motion of the Romans mass

In supergravity, $m$ is a parameter. In the formulation with a nine-form potential [5], it is already a field, constrained by ${\rm d}m=0$, but its constant value is not varied. Here, the variational principle of Sec. 2.2 leaves all boundary values free, so that the constant mode of $A_{0}$, whose variation is, by (25) and (27), $\delta A_{0}=\delta({\cal V}^{5/2})\,m+{\cal V}^{5/2}\,\delta m$, is varied together with the other fields. Its equation is contained in the Gauss law of $A_{0}$, ${\rm D}A_{10}=A_{3}A_{8}$. This is an eleven-form: it has no local content on $M_{10}$, and its content is global.

Suppose first that the holonomy is trivial, so that ${\cal V}$ and the forms $F_{p}$ of (39) are globally defined on $M_{11}$. The Gauss law then reads ${\rm d}F_{10}=H_{3}F_{8}$, and Stokes’ theorem gives

$$\int_{M_{10}}F_{10}=\int_{M_{11}}H_{3}\,F_{8}\,.$$

Conversely, since $H^{11}(M_{11},M_{10};\mathbb{R})\cong\mathbb{R}$ for connected $M_{11}$, a ten-form on $M_{11}$ with a given exterior derivative and a given restriction to $M_{10}$ exists if and only if this condition holds. Equation (45) is therefore the whole content of the Gauss law: it is the condition for $A_{10}$, whose boundary value is fixed by (18), to extend over $M_{11}$.

When $B_{2}$ also extends over $M_{11}$, the right-hand side of (45) is a boundary term. By the Gauss laws ${\rm d}F_{2k}=H_{3}F_{2k-2}$ of the other even forms,

$$H_{3}F_{8}={\rm d}\Big[B_{2}F_{8}-\tfrac{1}{2}\,B_{2}^{2}F_{6}+\tfrac{1}{6}\,B_{2}^{3}F_{4}-\tfrac{1}{24}\,B_{2}^{4}F_{2}+\tfrac{1}{120}\,B_{2}^{5}F_{0}\Big]\,,$$

and (45) becomes

$$\int_{M_{10}}\big(e^{-B_{2}}F\big)_{10}=0\,,\qquad F=\sum_{k=0}^{5}F_{2k}\,,$$

where the subscript denotes the component of degree ten. The polyform $e^{-B_{2}}F$ is closed by (40), and its periods are Page charges [64]: the condition is that the Page charge of degree ten vanishes.

From the ten-dimensional point of view, (47) is unexpected, since no equation arises from varying a parameter. Here, $m$ is varied, and (47) is its equation of motion in the reduced action. To see this, let $\mathcal{L}$ be the full integrand of (35), including the Chern–Simons terms, and differentiate it with respect to $m$ at fixed potentials. The result involves the Hodge duals of the electric field strengths, which the duality relations (41), the equations of motion of the magnetic fields on $M_{10}$, convert into $F_{6}$, $F_{8}$ and $F_{10}$. Using also (27), one finds

$$\frac{\partial\mathcal{L}}{\partial m}=i\,\Big[\big(e^{-B_{2}}F\big)_{10}-\tfrac{1}{24}\,{\rm d}\big(B_{2}^{4}\,C_{1}\big)\Big]\,.$$

When the potentials are globally defined on $M_{10}$, the exact term integrates to zero, and (47) becomes

$$\frac{\partial S_{\rm bTFT}}{\partial m}=0\,.$$

In the reduction of Sec. 3, $m$ appeared as an integration constant; the eleven-form Gauss law is its equation of motion. The classical solutions of our action are thus the solutions of Romans’ equations for which the action is also stationary with respect to $m$, a condition that has no counterpart in supergravity. In this respect, the Romans mass is a global dynamical variable, like the cosmological constant in the formulation of Ref. [56].

Three remarks are in order. First, for $m\neq 0$, the condition (49) follows from the field equations. The action (35) is invariant under the rigid transformation (42), which rescales $m$ by $\lambda_{0}^{-5}$, and for globally defined potentials the corresponding Noether identity gives $m\,\partial S_{\rm bTFT}/\partial m=0$ on shell. Only at $m=0$ is (47) a new condition: it constrains configurations of massless type IIA that supergravity would allow. The configurations excluded by (47) are recovered if the pair $(A_{0},A_{10})$ carries the Dirichlet condition $A_{0}=0$ on $M_{10}$ instead of the twisted condition (Sec. 6.2). Since $A_{0}$ is then fixed, $m$ is not varied. The Gauss law still gives (47), but it now constrains only the boundary value of $A_{10}$, which is free. The result is massless type IIA as in supergravity. Second, when $B_{2}$ does not extend over $M_{11}$, the condition remains in the form (45), which depends on the extension of $H_{3}$ and $F_{8}$, as the Chern–Simons term does (Sec. 4.1). Third, when the holonomy acts nontrivially on $A_{0}$, there is no covariantly constant section, the corresponding relative cohomology group vanishes, and the Gauss law imposes no condition; we show in Sec. 5.2 that there is then no constant mode to vary either.

These statements assume that $M_{10}$ is closed. Otherwise, the variational principle must be supplemented by conditions in the asymptotic region. If $A_{0}$ is held fixed there, its constant mode is not varied, and $m$ labels a sector of the theory, as in supergravity. Equation (45) then acquires a contribution from the asymptotic region, and determines the flux of $A_{10}$ through it instead of constraining the fields on $M_{10}$.

## 5 Holonomies and branes

Romans’ action is recovered locally. Globally, our action also contains the $\mathrm{GL}(1,\mathbb{R})$ connection, which the Gauss laws require to be flat. Since the action is written in terms of this connection and the field strengths, rather than the dilaton and the potentials, its global structure is visible in the action itself: monodromies are holonomies of the flat connection, and branes enter as currents in the Gauss laws. In actions written in terms of potentials, such as the duality-symmetric actions of PST type [6, 7], these features are not built in. We describe the holonomies (Sec. 5.1), the constraints that the Romans mass, the fluxes and the branes impose on them (Sec. 5.2), and the defects on which the hypersurface dual to the $\mathrm{O}(1)$ holonomy ends (Sec. 5.3). The analysis is classical: the $\mathbb{R}^{+}$ holonomies rely on the rigid scaling (42), which the quantization of the fluxes is expected to break (Sec. 7).

### 5.1 Wilson lines and holonomies

Since $\mathrm{O}(1)$ is discrete, a $\mathrm{GL}(1,\mathbb{R})$ connection is a pair $(A_{1},L)$ of a one-form and a real line bundle. On the overlap of two patches $U_{i}$ and $U_{j}$, the even forms are glued by signs $\sigma_{ij}=\pm 1$, as in (9), which are the transition functions of $L$. Being constant, they do not shift $A_{1}$, which is a globally defined one-form; $L$ enters only through the even forms, which are its sections. A gauge transformation (9) with locally constant signs $\sigma_{i}$ changes $\sigma_{ij}$ to $\sigma_{i}\,\sigma_{ij}\,\sigma_{j}$, and leaves invariant the first Stiefel–Whitney class $w_{1}(L)\in H^{1}(M_{11};\mathbb{Z}_{2})$. Its evaluation $\langle w_{1}(L),\gamma\rangle\in\mathbb{Z}_{2}$ on a loop $\gamma$ is $1$ if the restriction of $L$ to $\gamma$ is a Möbius band, and $0$ if it is a cylinder.

Parallel transport along a curve $\gamma$ from a point $x$ to a point $y$ is the element

$$\lambda_{\gamma}=\sigma_{\gamma}\,\exp\Big(\tfrac{1}{2}\int_{\gamma}A_{1}\Big)\,,$$

where $\sigma_{\gamma}=\pm 1$ is the product of the transition functions of $L$ met along $\gamma$; this sign cannot be written in terms of $A_{1}$, since $-1$ lies in the other component of $\mathrm{GL}(1,\mathbb{R})$. Under a gauge transformation (6), $\lambda_{\gamma}\to\lambda(y)\,\lambda_{\gamma}\,\lambda(x)^{-1}$. In the representation with weight $w$ and parity $\eta$, $\lambda_{\gamma}$ acts by the Wilson line

$$W_{w,\eta}(\gamma)=|\lambda_{\gamma}|^{2w}\,\sigma_{\gamma}^{\eta}=\exp\Big(w\int_{\gamma}A_{1}\Big)\,\sigma_{\gamma}^{\eta}\,,$$

which transports the zero-forms of this representation that are covariantly constant along $\gamma$.

Two fields have homogeneous Gauss laws, ${\rm D}A_{0}=0$ and ${\rm D}A_{3}=0$. The zero-form $A_{0}$ is covariantly constant along $\gamma$; for $A_{3}$, only its flux is determined along a curve. Let $\Sigma$ be a closed oriented three-dimensional submanifold on which the holonomy is trivial, so that $A_{1}$ can be gauged to zero on $\Sigma$. We carry $\Sigma$ along $\gamma$, with position $\Sigma_{x}$ at the point $x$, and set $\Phi_{3}(x)=\int_{\Sigma_{x}}A_{3}$ in this gauge. Since $A_{1}$ is flat, Stokes’ theorem on the region swept gives ${\rm d}\Phi_{3}=w_{3}\,A_{1}\,\Phi_{3}$ along $\gamma$. With $\Phi_{0}=A_{0}$, both are transported by the Wilson line,

$$\Phi_{p}(y)=W_{p}(\gamma)\,\Phi_{p}(x)\,,\qquad W_{p}(\gamma)\equiv W_{w_{p},\eta_{p}}(\gamma)=\lambda_{\gamma}^{2w_{p}}\,,\qquad p=0,3\,,$$

with $W_{0}(\gamma)=\lambda_{\gamma}^{5}$ and $W_{3}(\gamma)=|\lambda_{\gamma}|^{-2}$ in the compact notation of (6). The fluxes of the other forms are discussed in Sec. 5.2.

For a closed curve, $\lambda_{\gamma}$ is the holonomy, and the Wilson loops are gauge invariant. We call $|\lambda_{\gamma}|$ and $\sigma_{\gamma}$ the $\mathbb{R}^{+}$ and $\mathrm{O}(1)$ holonomies. The first is fixed by the period of $A_{1}$ around $\gamma$, and the second by the topology of $L$, $\sigma_{\gamma}=(-1)^{\langle w_{1}(L),\gamma\rangle}$; it acts on each field as $\sigma_{\gamma}^{\eta_{p}}$, so that around a loop on which $L$ is a Möbius band the even forms change sign and the odd forms do not. For a flat connection, the holonomy depends only on the homotopy class of $\gamma$, and the flat connections up to gauge are

$$\mathrm{Hom}\big(\pi_{1}(M_{11}),\mathrm{GL}(1,\mathbb{R})\big)\cong H^{1}(M_{11};\mathbb{R})\times H^{1}(M_{11};\mathbb{Z}_{2})\,.$$

The periods of $A_{1}$ are a continuous modulus, and $w_{1}(L)$ a discrete one.

In type IIA, a nontrivial $\mathbb{R}^{+}$ holonomy is a monodromy of the dilaton, which shifts by $\Delta\phi=4\log|\lambda_{\gamma}|$ around $\gamma$, as in the J-folds of type IIB, whose monodromy is hyperbolic [65, 66, 38]. A nontrivial $\mathrm{O}(1)$ holonomy is a $(-1)^{F_{L}}$ monodromy, under which the RR fields change sign: $\mathrm{O}(1)$ is generated by $(-1)^{F_{L}}$ (Sec. 4.3), and $L$ is the $\mathbb{Z}_{2}$ gauge field of this symmetry. Such monodromies occur around a circle with a Wilson line for $(-1)^{F_{L}}$ in type IIA [67], and around the reflection seven-branes of Sec. 5.3; in type IIB, the latter are holonomies of the reflections that extend $\mathrm{SL}(2,\mathbb{R})$ to $\mathrm{SL}^{\pm}(2,\mathbb{R})$ [68, 38]. The Poincaré dual of $w_{1}(L)$ is represented by a hypersurface $\mathcal{Y}^{\mathrm{O}(1)}$ across which the fields are glued by $(-1)^{F_{L}}$, and $\sigma_{\gamma}=(-1)^{\#(\gamma\cap\mathcal{Y}^{\mathrm{O}(1)})}$, where $\#(\gamma\cap\mathcal{Y}^{\mathrm{O}(1)})$ is the number of times $\gamma$ crosses $\mathcal{Y}^{\mathrm{O}(1)}$. This hypersurface is not a physical object: like a Dirac sheet, its position is a choice of gauge, and it cannot be detected locally, since every term of the action contains an even number of RR fields. Only its homology class is physical, or, if it ends in the interior of $M_{11}$, its boundary (Sec. 5.3).

The holonomies (53) are those of loops in $M_{11}$, while the monodromies of type IIA are defined around loops in $M_{10}$. Since the connection is flat and abelian, a loop of $M_{10}$ that bounds a surface in $M_{11}$ has trivial holonomy, unless $\mathcal{Y}^{\mathrm{O}(1)}$ ends in the interior (Sec. 5.3). For $M_{10}=S^{1}\times\mathbb{R}^{9}$, a monodromy around the circle is thus excluded if $M_{11}=D^{2}\times\mathbb{R}^{9}$, and allowed if $M_{11}=S^{1}\times\mathbb{R}^{9}\times\mathbb{R}_{\geq 0}$. The fluxes are restricted in the same way: where the holonomy is trivial, $H_{3}$ is closed on $M_{11}$, and its flux vanishes through every cycle of $M_{10}$ that bounds in $M_{11}$. Classically, different fillings of the same boundary therefore allow different configurations on it; quantum mechanically, we expect to require that the result not depend on the filling, which should lead to quantization conditions (Sec. 7).

### 5.2 The Romans mass, fluxes and branes

Classically, the massless theory without fluxes allows any holonomy, and twisted circle reductions of massless type IIA by the dilaton scaling are known [69, 58]. The Romans mass and the fluxes restrict it. Without sources, the Gauss law ${\rm D}A_{0}=0$ makes $A_{0}$ covariantly constant, so that, by (52), transport around a loop $\gamma$ multiplies it by $W_{0}(\gamma)$. Since $A_{0}$ is a section of the real line bundle $L$ of Sec. 5.1, it must also return to its value. Hence

$$\big(W_{0}(\gamma)-1\big)\,A_{0}=0\,:$$

a nontrivial holonomy forces $A_{0}=0$, that is, $m=0$, as a flat bundle admits a nonzero covariantly constant section only if its holonomy acts trivially on it.

D8-branes relax this condition. Here we keep only what the holonomies require; a full discussion of the branes will be given in a forthcoming paper [42]. A D8-brane is a source for the Gauss law of $A_{0}$,

$${\rm D}A_{0}=J_{1}\,,\qquad J_{1}=\sum_{j}q_{j}\,\delta_{j}\,.$$

Here $q_{j}$ is the charge of the $j$-th D8-brane, and $\delta_{j}$ is the Poincaré dual of a hypersurface $\mathcal{Y}_{j}\subset M_{11}$, a delta-function one-form supported on $\mathcal{Y}_{j}$ and normalized by $\int_{M_{11}}\omega\,\delta_{j}=\int_{\mathcal{Y}_{j}}\omega$ for any ten-form $\omega$. The hypersurface $\mathcal{Y}_{j}$ ends on the world-volume of the brane in $M_{10}$. The charges $q_{j}$ are sections of the line bundle $L$ over $\mathcal{Y}_{j}$ with the weight $\frac{5}{2}$ of $A_{0}$, which makes (55) covariant under (6). Consistency then requires them to be covariantly constant: since ${\rm D}^{2}=0$ and $\delta_{j}$ is closed in the interior of $M_{11}$, applying ${\rm D}$ to (55) gives $\sum_{j}({\rm D}q_{j})\,\delta_{j}=0$, that is,

$${\rm D}q_{j}={\rm d}q_{j}-\tfrac{5}{2}\,A_{1}\,q_{j}=0\quad\text{on }\mathcal{Y}_{j}\,,$$

with $A_{1}$ pulled back to $\mathcal{Y}_{j}$. On the local solution of Sec. 3.2, $q_{j}={\cal V}^{5/2}n_{j}$, where $n_{j}$ is the D8-brane charge [2, 3], and (56) states that $n_{j}$ is constant along the brane.

The source arises from the coupling of $A_{10}$ to $\mathcal{Y}_{j}$,

$$S_{\rm D8}=i\sum_{j}\int_{\mathcal{Y}_{j}}q_{j}\,A_{10}=i\int_{M_{11}}A_{10}\,J_{1}\,,$$

whose variation with respect to $A_{10}$, added to that of the term $-i\,A_{10}\,{\rm D}A_{0}$ of (15), gives (55); it is neutral, since $q_{j}$ carries the weight $\frac{5}{2}$.

The other Gauss laws constrain the source further. Applying ${\rm D}$ to ${\rm D}A_{2}=A_{3}A_{0}$ gives $A_{3}J_{1}=0$: either $A_{3}$ pulls back to zero on $\mathcal{Y}_{j}$, or the higher even forms are sourced as well, ${\rm D}_{H}A=J$ with ${\rm D}_{H}={\rm D}-A_{3}$ and $A=\sum_{k}A_{2k}$, by a current with ${\rm D}_{H}J=0$. Such a current is $J=\sum_{j}q_{j}\,e^{\mathcal{F}_{j}}\delta_{j}$, where the world-volume flux $\mathcal{F}_{j}$ of the D8-brane is a two-form on $\mathcal{Y}_{j}$ with the weight of $A_{3}$ and ${\rm D}\mathcal{F}_{j}=A_{3}$. It also makes the coupling independent of the auxiliary hypersurfaces. By ${\rm D}A_{10}=A_{3}A_{8}$, a deformation of $\mathcal{Y}_{j}$ at fixed boundary changes (57) by the integral of $q_{j}A_{3}A_{8}$ over the region swept, and the terms in $\mathcal{F}_{j}$ compensate this change: $J$ corresponds to the coupling $i\sum_{j}\int_{\mathcal{Y}_{j}}q_{j}\,\big(e^{-\mathcal{F}_{j}}A\big)_{10}$, with the signs of the kinetic terms in (1), whose integrand is closed wherever $\mathcal{F}_{j}$ extends. Finally, applying ${\rm d}$ to the Gauss law of $A_{9}$ leaves terms such as $\tfrac{5}{2}J_{1}A_{10}$, so that this Gauss law must in general be sourced as well, by a current coupled to $A_{1}$. These sources, the world-volume fields and the global form of these statements are left to that paper; the argument below uses only (55).

Figure 1: D8-branes and the hypersurface $\mathcal{Y}^{\mathrm{O}(1)}$. Blue lines are hypersurfaces $\mathcal{Y}_{j}$, blue dots D8-branes, orange dashed lines $\mathcal{Y}^{\mathrm{O}(1)}$, and red lines loops. The upper panels are local in the bulk and show properties of $\mathcal{Y}^{\mathrm{O}(1)}$: (a) a component of $\mathcal{Y}^{\mathrm{O}(1)}$ that bounds a region can be removed; (b) the charge of $\mathcal{Y}_{j}$ changes sign across $\mathcal{Y}^{\mathrm{O}(1)}$, so that moving $\mathcal{Y}^{\mathrm{O}(1)}$ across $\mathcal{Y}_{j}$ reverses $n_{j}$. The lower panels show, in a cross-section of a solid torus like that of Figure 2, configurations that are set aside; the horizontal direction is the non-contractible cycle, with the left and right edges identified, and the top and bottom edges lie on $M_{10}$. (c) A hypersurface that ends on a brane–anti-brane pair is crossed in both directions relative to its orientation (arrows), and does not contribute to $N$. (d) If $\mathcal{Y}_{j}$ contains a loop $c$ that crosses $\mathcal{Y}^{\mathrm{O}(1)}$ once, $n_{j}$ comes back as $-n_{j}$, and the charge vanishes.

Figure 2: D8-branes and the curve $\gamma$, schematically. The solid torus is $M_{11}$, and its surface is $M_{10}$. The discs $\mathcal{Y}_{j}$ are the hypersurfaces of (55), and their boundaries on $M_{10}$ are the D8-branes. The curve $\gamma$ is a loop based at $x_{0}$, around the non-contractible cycle of $M_{11}$. It crosses $\mathcal{Y}_{1}$ three times, the second time against the orientation, so that these crossings contribute $n_{1}-n_{1}+n_{1}=n_{1}$ to $N$ in (58), and each of the other discs once. The orange disc is the hypersurface $\mathcal{Y}^{\mathrm{O}(1)}$ of Sec. 5.1, across which the fields are glued by $(-1)^{F_{L}}$. It is placed just before $x_{0}$, so that $\gamma$ crosses it once, at the end of the turn, and $\sigma_{\gamma}=-1$. Following $F_{0}$ once around $\gamma$ gives (58).

To see how D8-branes relax (54), we follow the Romans mass around a loop. Along a curve from a base point $x_{0}$, ${\cal V}(x)={\cal V}(x_{0})\exp\int_{x_{0}}^{x}A_{1}$, and the local solution of Sec. 3.2 gives $A_{0}={\cal V}^{5/2}F_{0}$ and $q_{j}={\cal V}^{5/2}n_{j}$. The dilaton factors then drop out, and $F_{0}$ obeys three rules: (i) it is constant away from the hypersurfaces; (ii) it jumps by $n_{j}$ across $\mathcal{Y}_{j}$; (iii) it changes sign across the hypersurface $\mathcal{Y}^{\mathrm{O}(1)}$ of Sec. 5.1, where the frame of the line bundle $L$ is reversed.

As noted in Sec. 5.1, only the parity of the number of crossings of $\mathcal{Y}^{\mathrm{O}(1)}$ is physical: $\mathcal{Y}^{\mathrm{O}(1)}$ can be moved by $\mathrm{O}(1)$ gauge transformations, and a component that bounds a region, such as the region between two parallel components, is removed by the transformation $\sigma=-1$ on that region (Figure 1a). By rule (iii), the charge of $\mathcal{Y}_{j}$ changes sign across $\mathcal{Y}^{\mathrm{O}(1)}$ (Figure 1b): moving $\mathcal{Y}^{\mathrm{O}(1)}$ across $\mathcal{Y}_{j}$ reverses $n_{j}$, so that a brane on one side of $\mathcal{Y}^{\mathrm{O}(1)}$ is an anti-brane on the other, and where $\mathcal{Y}_{j}$ meets $\mathcal{Y}^{\mathrm{O}(1)}$, its charge changes sign along $\mathcal{Y}_{j}$. When $\mathcal{Y}^{\mathrm{O}(1)}$ can be moved off $\mathcal{Y}_{j}$, this is a choice of gauge.

Two kinds of configurations can be set aside. A hypersurface that ends on a brane–anti-brane pair, or on a D8-brane on a contractible or separating cycle, is crossed by every loop equally often in both directions, and never contributes (Figure 1c). The intersection of $\mathcal{Y}_{j}$ with $\mathcal{Y}^{\mathrm{O}(1)}$ cannot be removed if the connected hypersurface $\mathcal{Y}_{j}$ contains a loop $c$ that crosses $\mathcal{Y}^{\mathrm{O}(1)}$ an odd number of times (Figure 1d). Following $\mathcal{Y}_{j}$ around $c$, $n_{j}$ then comes back as $-n_{j}$, so that $n_{j}=0$. The same holds if the dilaton has a monodromy along $c$: $n_{j}$ is constant along the brane, but $q_{j}={\cal V}^{5/2}n_{j}$ must return to its value while ${\cal V}$ does not. Both cases follow from $\big(W_{0}(c)-1\big)\,q_{j}=0$, as (54) did. Since the world-volume of the brane lies in $\mathcal{Y}_{j}$, a D8-brane cannot wrap a cycle around which the dilaton or $(-1)^{F_{L}}$ has a monodromy; only the latter is expected to survive in the quantum theory (Sec. 7).

We now follow $F_{0}$ around a loop $\gamma$ based at $x_{0}$ and transverse to the hypersurfaces and to $\mathcal{Y}^{\mathrm{O}(1)}$ (Figure 2). At each crossing of $\mathcal{Y}_{j}$, $F_{0}$ changes by $n_{j}$ or $-n_{j}$, according to the orientation of the crossing. By the rules above, we place $\mathcal{Y}^{\mathrm{O}(1)}$ away from the charged hypersurfaces, so that $\gamma$ crosses it at most once, just before it returns to $x_{0}$. After one turn,

$$F_{0}^{\prime}(x_{0})=\sigma_{\gamma}\big(m_{0}+N\big)\,,\qquad{N=\sum_{k}\epsilon_{k}\,n_{j_{k}}}\,,\qquad m_{0}=F_{0}(x_{0})\,,$$

where $k$ labels the crossings of $\gamma$ with the hypersurfaces, $\mathcal{Y}_{j_{k}}$ is the hypersurface crossed at the $k$-th crossing, and $\epsilon_{k}=\pm 1$ is the sign of that crossing relative to the orientation of $\mathcal{Y}_{j_{k}}$. Further, $\sigma_{\gamma}=(-1)^{\langle w_{1}(L),\gamma\rangle}$ is $-1$ if $\gamma$ crosses $\mathcal{Y}^{\mathrm{O}(1)}$ and $1$ otherwise. With $\mathcal{Y}^{\mathrm{O}(1)}$ placed elsewhere, the branes beyond it would count as anti-branes, with the same $N$.

Closing the loop brings in the dilaton: after one turn, ${\cal V}(x_{0})$ has become ${\cal V}^{\prime}(x_{0})={\cal V}(x_{0})\exp\oint_{\gamma}A_{1}$. Since $A_{0}={\cal V}^{5/2}F_{0}$ is single-valued, ${\cal V}^{\prime}(x_{0})^{5/2}F_{0}^{\prime}(x_{0})={\cal V}(x_{0})^{5/2}m_{0}$, that is,

$$m_{0}=W_{0}(\gamma)\,\big(m_{0}+N\big)\,,\qquad W_{0}(\gamma)=\sigma_{\gamma}\Big(\frac{{\cal V}^{\prime}(x_{0})}{{\cal V}(x_{0})}\Big)^{\frac{5}{2}}\,,$$

where $W_{0}(\gamma)$ is the holonomy (52). For $N=0$, this is (54). For $m_{0}+N\neq 0$, it gives

$$W_{0}(\gamma)=\frac{m_{0}}{m_{0}+N}\,.$$

For $m_{0}\neq 0$, the holonomy is thus fixed by the D8-brane charges, including its $\mathrm{O}(1)$ part: $\sigma_{\gamma}=-1$ precisely when the Romans mass comes back with the opposite sign, and all RR fields are then reversed together around $\gamma$. This is possible only because $\mathrm{O}(1)$ is gauged; with the gauge group $\mathbb{R}^{+}$, only $\sigma_{\gamma}=1$ would be allowed. The base point enters only through $m_{0}$ and $N$, which change together when $x_{0}$ is moved, and for several independent loops it suffices to impose (59) on a set of generators of $H_{1}(M_{11})$.

Equation (60) presupposes $m_{0}\neq 0$ and $m_{0}+N\neq 0$. If $m_{0}=0$, (59) gives $N=0$ for any holonomy, so that a Romans mass that returns to zero from $m_{0}\neq 0$ is excluded. Conversely, $N\neq 0$ requires $W_{0}(\gamma)\neq 1$, which fixes the Romans mass, $m_{0}=N\,W_{0}(\gamma)/\big(1-W_{0}(\gamma)\big)$; the solution of (55) is then unique, with no constant mode left to vary, as anticipated in Sec. 4.4. For a loop that bounds a surface in $M_{11}$, the holonomy is trivial (Sec. 5.1; see Sec. 5.3 for the exception), and $N=0$: the familiar vanishing of the total charge on a closed manifold is the case of trivial holonomy. For instance, let $M_{10}=S^{1}\times M_{9}$, with D8-branes wrapping $M_{9}$ at points $\theta_{j}$ of the circle. For $M_{11}=D^{2}\times M_{9}$, the circle bounds a disc, and $N=0$. For $M_{11}=S^{1}\times X_{10}$, with $\partial X_{10}=M_{9}$, each brane bounds $\{\theta_{j}\}\times X_{10}$, and $N\neq 0$ is allowed, with the holonomy around the circle fixed by (60); Figure 2 is the case $M_{9}=S^{1}$, $X_{10}=D^{2}$. Branes on separating cycles, on the other hand, never contribute to $N$, so that the sum of all the charges is not constrained (Figure 1c).

In type IIA terms, (60) states that $A_{0}=e^{5\phi/4}F_{0}$ returns to its value around $\gamma$, although neither factor does: the jumps of the Romans mass across the D8-branes compensate the monodromy of the dilaton, $e^{5\Delta\phi/4}=m_{0}/(m_{0}+N)$ for $\sigma_{\gamma}=1$. Equivalently, the Romans potential, proportional to $e^{5\phi/2}m^{2}=A_{0}^{2}$, is single-valued, a form of the relation that does not depend on the normalization of $A_{1}$ and $\lambda$.

The relation (60) is classical. A nontrivial $\mathbb{R}^{+}$ holonomy rescales the fluxes through (42), which is incompatible with their quantization (Sec. 7). In the quantum theory, only $W_{0}(\gamma)=\pm 1$ can remain, that is, $N=0$ or $N=-2m_{0}$: a nonzero total charge requires a $(-1)^{F_{L}}$ monodromy, and fixes $m_{0}=-N/2$. For two D8-branes of unit charge on a circle, for instance, the Romans mass is $-1$, $0$ and $1$ in the three regions into which the branes and $\mathcal{Y}^{\mathrm{O}(1)}$ divide the circle, and $\mathcal{Y}^{\mathrm{O}(1)}$ identifies $1$ with $-1$. Without D8-branes, a $(-1)^{F_{L}}$ monodromy requires $m_{0}=0$, as for the circle with a Wilson line for $(-1)^{F_{L}}$ [67].

In the massless theory, (54) is empty, but the three-form, the other field with a homogeneous Gauss law, obeys a similar constraint. (In the massive theory, this constraint is automatic: without sources, the Gauss law of $A_{2}$ gives $A_{0}A_{3}={\rm D}A_{2}$, the counterpart of $mH_{3}={\rm d}F_{2}$ in Romans’ theory, so that $\Phi_{3}$ vanishes wherever $A_{0}\neq 0$.) The flux $\Phi_{3}$ of $A_{3}$ through a closed three-cycle $\Sigma$ is transported by (52) with $W_{3}(\gamma)=|\lambda_{\gamma}|^{-2}$. This is not a change of the flux of $H_{3}$: on the local solution (39), $\Phi_{3}(x)={\cal V}(x)^{-1}\,h$, where $h=\int_{\Sigma_{x}}H_{3}$ does not depend on $x$, and the Wilson line is the ratio of the dilaton factors at the two ends of $\gamma$. A condition arises only for a closed curve with a nontrivial holonomy. If $\Sigma$ returns to itself after one turn, with its orientation, the flux of $A_{3}$, which is unchanged by the higher-form gauge transformations that may glue $A_{3}$ across patches, must return to its value, while (52) multiplies it by $W_{3}(\gamma)$. Hence

$$\big(W_{3}(\gamma)-1\big)\,\Phi_{3}=0\,.$$

For example, on $S^{1}\times\Sigma$ with $A_{1}=\alpha\,{\rm d}\theta$, so that the dilaton $\phi=2\alpha\theta$ is not periodic, a constant flux $H_{3}=h\,{\rm vol}_{\Sigma}$, with $\int_{\Sigma}{\rm vol}_{\Sigma}=1$, corresponds to $A_{3}=h\,e^{-\alpha\theta}\,{\rm vol}_{\Sigma}$. This form satisfies ${\rm D}A_{3}=0$ but is not periodic, and no higher-form gauge transformation can glue its values at $\theta=0$ and $\theta=2\pi$, since their difference has a nonzero integral over $\Sigma$. Hence $h=0$, just as (54) requires $m=0$. In type IIA terms, a monodromy of the dilaton excludes $H_{3}$ fluxes through cycles that return to themselves, whereas a $(-1)^{F_{L}}$ monodromy, under which $H_{3}$ is even, does not.

NS5-branes can be included in the same way for the three-form, although less completely. Their world-volume theory, whose anomaly involves $X_{8}$ (Sec. 4.2), is beyond the scope of this paper, and for $m\neq 0$ they cannot appear alone: an NS5-brane is a source ${\rm D}A_{3}=J_{4}=\sum_{j}q_{j}\,\delta_{j}$, and applying ${\rm D}$ to ${\rm D}A_{2}=A_{3}A_{0}$ gives $J_{4}A_{0}=0$, so that the Gauss law of $A_{2}$ must be sourced as well, by D6-branes ending on the NS5-branes [70]. With this proviso, the source arises from the coupling $-i\sum_{j}\int_{\mathcal{Y}_{j}}q_{j}\,A_{7}$, where $\mathcal{Y}_{j}\subset M_{11}$ is now seven-dimensional and ends on the world-volume of the brane. The charges have the weight $-1$ of $A_{3}$ and no parity, so that NS5-branes, unlike D8-branes, are not reversed by the $\mathrm{O}(1)$ holonomy, and their hypersurfaces may cross $\mathcal{Y}^{\mathrm{O}(1)}$ freely. The flux $\Phi_{3}$ jumps by $q_{j}$ wherever the region swept by $\Sigma$ meets $\mathcal{Y}_{j}$, and the argument that led to (60) gives

$$W_{3}(\gamma)=\frac{h_{0}}{h_{0}+N_{5}}\,,$$

where $h_{0}$ is the flux of $H_{3}$ through $\Sigma$ at the base point and $N_{5}$ is the total NS5-brane charge met. Since $W_{3}(\gamma)>0$, $h_{0}$ and $h_{0}+N_{5}$ have the same sign. In type IIA terms, the change of the flux of $H_{3}$ across the NS5-branes compensates the monodromy of the dilaton, $e^{-\Delta\phi/2}=h_{0}/(h_{0}+N_{5})$. Without monodromy, (62) is the vanishing of the total NS5-brane charge on the closed four-manifold swept by $\Sigma$, the only case that can remain in the quantum theory.

For the RR forms, whose Gauss laws ${\rm D}A_{2k}=A_{3}A_{2k-2}$ are inhomogeneous, the flux through a closed $2k$-dimensional $\Sigma$ also changes by the integral of $A_{3}A_{2k-2}$ over the region swept. Where this term vanishes, as for the first nonvanishing form of the chain, the flux is transported by $W_{2k}(\gamma)$, and (61) holds with $\Phi_{2k}$ in place of $\Phi_{3}$. Since $\eta_{2k}=1$, such a flux is then excluded by a $(-1)^{F_{L}}$ monodromy as well as by a monodromy of the dilaton. In general, the same holds for the Page combination $\big(e^{-\beta}A\big)_{2k}$, with ${\rm D}\beta=A_{3}$ (Sec. 4.4). These statements assume that there are no brane sources, which would source the Gauss laws of the RR forms as well; the relations (60) and (62) involve only the sources of $A_{0}$ and $A_{3}$, and are not affected.

### 5.3 The ends of $\mathcal{Y}^{\mathrm{O}(1)}$: reflection seven-branes

Figure 3: The R7-brane in place of a non-contractible cycle. (a) A section of the solid torus of Figure 2 along its core, with a single hypersurface $\mathcal{Y}_{j}$ of charge $n$ (blue), whose ends on $M_{10}$ are D8-branes, and the hypersurface $\mathcal{Y}^{\mathrm{O}(1)}$ (orange); the loop $\gamma$ goes around the hole. (b) The plane transverse to an R7-brane in $M_{10}$, with a D8-brane of charge $n$ ending on it; the loop $\gamma$ links the brane, which is the end of $\mathcal{Y}^{\mathrm{O}(1)}$. In both cases, $\gamma$ crosses the D8-brane hypersurface and $\mathcal{Y}^{\mathrm{O}(1)}$ once, and with trivial $\mathbb{R}^{+}$ holonomy the Romans mass is $-n/2$ and $n/2$ on the two sides, values identified across $\mathcal{Y}^{\mathrm{O}(1)}$. For $n=0$, it vanishes. Panel (b) is the limit of panel (a) in which the hole shrinks to a point.

So far, $L$ has been defined on all of $M_{11}$, so that $\mathcal{Y}^{\mathrm{O}(1)}$ does not end in the interior. This can be relaxed by letting $\mathcal{Y}^{\mathrm{O}(1)}$ end on a submanifold $\mathcal{R}\subset M_{11}$ of codimension two, around which the $\mathrm{O}(1)$ holonomy is $\sigma=-1$. A small loop around $\mathcal{R}$ then behaves as the loop around the non-contractible cycle of Figure 2, and $\mathcal{R}$ can be viewed as the limit of that cycle in which its hole shrinks to a locus of codimension two (Figure 3). The results of Sec. 5.2 therefore carry over, and we describe only what is new. These loci, like the hypersurfaces of the D8-branes, will be treated in general in the forthcoming paper [42] mentioned in Sec. 5.2. The hypersurface $\mathcal{Y}^{\mathrm{O}(1)}$ and the locus $\mathcal{R}$ are of different nature. The position of $\mathcal{Y}^{\mathrm{O}(1)}$ is a choice of frame for $L$, which an $\mathrm{O}(1)$ gauge transformation changes, as for a Dirac sheet. A loop around $\mathcal{R}$, by contrast, crosses $\mathcal{Y}^{\mathrm{O}(1)}$ once wherever it is placed, so that $\mathcal{R}$ cannot be removed, as a monopole cannot. Its position in the interior is nevertheless unobservable, since the bulk is topological, and only its end on $M_{10}$, the world-volume of the R7-brane discussed below, is fixed, as for the hypersurfaces $\mathcal{Y}_{j}$ and the D8-branes on which they end. The locus $\mathcal{R}$ is not a source in the Gauss laws, and $A_{1}$ remains flat. It is instead a magnetic source for $L$, as a monopole is for a $\mathrm{U}(1)$ gauge field. The $\mathrm{O}(1)$ holonomy of a loop is measured by the delta-form $\delta_{\mathcal{Y}^{\mathrm{O}(1)}}$ of the hypersurface, which counts its crossings and represents $w_{1}(L)$. Since $\mathcal{Y}^{\mathrm{O}(1)}$ ends on $\mathcal{R}$, this form is no longer closed: ${\rm d}\delta_{\mathcal{Y}^{\mathrm{O}(1)}}=\delta_{\mathcal{R}}$ mod $2$, just as the Bianchi identity ${\rm d}F=0$ fails at a monopole.

Where $\mathcal{R}$ meets $M_{10}$, it leaves the world-volume of a seven-brane around which the RR fields return with the opposite sign, the reflection seven-brane, or R7-brane, of $(-1)^{F_{L}}$. R7-branes were first proposed in type IIB, as non-supersymmetric objects required by the cobordism conjecture [71, 68, 72], and the $(-1)^{F_{L}}$ R7-brane exists in type IIA as well, as a vortex of the $\mathbb{Z}_{2}$ gauge field of $(-1)^{F_{L}}$ [73, 74]. Here this gauge field is the line bundle $L$, and the topological bulk also contains the Romans mass and the D8-branes, which leads to the constraints derived below. The core of the R7-brane, its tension and its world-volume degrees of freedom are beyond the bulk theory, as for the D8-brane, but the configurations around it are not.

The data of Sec. 5.1 change accordingly. The Wilson lines are now defined for curves that avoid $\mathcal{R}$, and the $\mathrm{O}(1)$ holonomy is still $\sigma_{\gamma}=(-1)^{\#(\gamma\cap\mathcal{Y}^{\mathrm{O}(1)})}$, but a loop that bounds in $M_{11}$ no longer has trivial holonomy if it links $\mathcal{R}$. The locus $\mathcal{R}$ need not reach $M_{10}$, and it has an effect even when no R7-brane appears on the boundary. Take $M_{10}=S^{1}\times M_{9}$. If it is filled by $M_{11}=D^{2}\times M_{9}$, the circle bounds a disc, and Sec. 5.1 excluded a $(-1)^{F_{L}}$ monodromy around it. A locus $\mathcal{R}=\{p\}\times M_{9}$ at a point $p$ of the disc, entirely in the interior, lifts this restriction: the circle now links $\mathcal{R}$, and the monodromy is allowed. In effect, removing $p$ turns the disc into an annulus, and the filling $D^{2}\times M_{9}$ behaves as $S^{1}\times M_{9}\times\mathbb{R}_{\geq 0}$. The fields are constrained as well. The even forms are sections of $L$, which changes sign around $\mathcal{R}$, so that, where they are continuous, they vanish there:

$$A_{2k}\big|_{\mathcal{R}}=0\,.$$

Around a small loop $\gamma$ linking the brane, the $\mathbb{R}^{+}$ holonomy is trivial when $A_{1}$ is regular near $\mathcal{R}$, so that $W_{0}(\gamma)=-1$, and (59) gives

$$N=-2m_{0}\,,$$

the relation found in Sec. 5.2 for a $(-1)^{F_{L}}$ monodromy, now on loops that bound in $M_{11}$. Without D8-branes, the Romans mass therefore vanishes near the R7-brane, in agreement with (63). A D8-brane can, however, end on the R7-brane, if the Romans mass is $-n_{j}/2$ and $n_{j}/2$ on its two sides, values identified across $\mathcal{Y}^{\mathrm{O}(1)}$ (Figure 3b): the D8-brane that ended on the inner boundary of Figure 3a now ends on the R7-brane. Locally, the jump of $A_{0}$ across $\mathcal{Y}^{\mathrm{O}(1)}$ acts as a current whose divergence on $\mathcal{R}$ cancels that of the D8-brane currents ending there, which keeps (55) and the coupling (57) consistent. In the same way, $H_{3}$ fluxes and NS5-branes are not constrained by the R7-brane, the first nonvanishing RR flux through a cycle carried around it vanishes without sources, and a D8-brane cannot encircle it (Figure 1d). If $F_{0}$ is integrally quantized, the charge ending on an R7-brane must be even; whether the R7-brane shifts the quantization, as orientifold planes do, is a question that the bulk theory does not answer.

The relation (64) has a counterpart in type I^(′), where the Romans mass changes sign under the reflection $I_{9}\Omega$ that defines the O8-planes, and the jump is compensated by D8-brane charge [63, 5]. In our action, $I_{9}\Omega$ is the symmetry $-\tau$ of Sec. 4.3. Since $\mathrm{O}(1)$ is gauged, gauging $\tau$ as well would allow a non-orientable $M_{11}$, with the Poincaré dual of $w_{1}(TM_{11})$ in the role of $\mathcal{Y}^{\mathrm{O}(1)}$, and would bring in the O8-planes and the defects on which their gluing hypersurfaces end. In M-theory, $(-1)^{F_{L}}$ and $I_{9}\Omega$ are both reflections accompanied by $C_{3}\to-C_{3}$, of the eleventh circle and of $x^{9}$ respectively [74]. The circle is therefore reversed around the R7-brane, which suggests that the massless configurations lift to non-orientable backgrounds, on which M-theory requires a $\mathrm{Pin}^{+}$ structure [77, 78]. A complete treatment, which requires the fermions, is left to future work.

## 6 Algebraic structure

The Gauss laws (13) are the Maurer–Cartan equation of a Lie superalgebra $\mathfrak{g}$ with ten generators, and $S_{\rm TFT}$ is its Chern–Simons functional. In this section, we describe $\mathfrak{g}$ (Sec. 6.1), write the boundary term in terms of a twist and discuss other boundary conditions (Sec. 6.2), and compare $\mathfrak{g}$ and the twist with known structures (Sec. 6.3).

### 6.1 The gauge superalgebra

We associate a generator $e_{p}$ of degree $1-p$ with each field $A_{p}$, so that the polyform $\Psi=\sum_{p}A_{p}\,e_{p}$ has total degree one. The RR generators $e_{2k}$ are then odd, and the NSNS generators $e_{1}$, $e_{3}$, $e_{7}$ and $e_{9}$ are even. With the convention $[A\,e,B\,f]=(-1)^{|e||B|}AB\,[e,f]$, where $|e|$ is the degree of $e$ and $|B|$ the form degree of $B$, the Maurer–Cartan equation ${\rm d}\Psi+\frac{1}{2}[\Psi,\Psi]=0$ reproduces the Gauss laws (13) for the brackets

$$\displaystyle[e_{1},e_{p}] \displaystyle=-w_{p}\,e_{p}\,,\qquad[e_{3},e_{2k}]=-e_{2k+2}\,,$$

$$\displaystyle[e_{0},e_{8}] \displaystyle=-e_{7}\,,\qquad[e_{2},e_{6}]=e_{7}\,,\qquad[e_{4},e_{4}]=-e_{7}\,,$$

$$\displaystyle[e_{3},e_{7}] \displaystyle=\tfrac{1}{2}\,e_{9}\,,\qquad[e_{0},e_{10}]=\tfrac{5}{4}\,e_{9}\,,\qquad[e_{2},e_{8}]=-\tfrac{3}{4}\,e_{9}\,,\qquad[e_{4},e_{6}]=\tfrac{1}{4}\,e_{9}\,,$$

together with those that follow by graded antisymmetry; all others vanish. The graded Jacobi identity is the integrability of the Gauss laws (Sec. 2.1). Unlike in type IIB, where all the generators are even [38], $\mathfrak{g}$ is a genuine superalgebra. After a rescaling of the generators, it is the superalgebra of the doubled formalism of massive type IIA [43, 44], completed by two brackets in the first line of (65), $[e_{1},e_{10}]$ and $[e_{3},e_{8}]$, which the Jacobi identity requires but which are invisible in ten dimensions (Sec. 6.3). What is new here is the use of its invariant pairing to write an eleven-dimensional Chern–Simons action.

The invariant pairing, $\langle[x,y],z\rangle=\langle x,[y,z]\rangle$, is

$$\langle e_{1},e_{9}\rangle=2\,,\qquad\langle e_{3},e_{7}\rangle=1\,,\qquad\langle e_{2k},e_{10-2k}\rangle=(-1)^{k+1}\,.$$

It is graded symmetric and pairs $e_{p}$ with $e_{10-p}$. On the odd RR generators, it is antisymmetric: it is the Mukai pairing of the RR fields. Up to normalization, it is the only invariant form that pairs $e_{p}$ with $e_{10-p}$, as an eleven-dimensional action requires. With the same sign convention as for the bracket, the bulk term (1) is

$$S_{\rm TFT}=\frac{i}{2}\int_{M_{11}}\langle\Psi,{\rm d}\Psi\rangle+\frac{i}{6}\int_{M_{11}}\langle\Psi,[\Psi,\Psi]\rangle\,,$$

that is, $i$ times the Chern–Simons functional of $\mathfrak{g}$. Given the Gauss laws, the bulk term is therefore unique up to normalization, including the relative coefficients in (1). As in type IIB, $S_{\rm TFT}$ is an AKSZ sigma model [79], whose boundary conditions fit the BV–BFV formalism [80].

The gauge transformations of (67), $\delta\Psi={\rm d}\Lambda+[\Psi,\Lambda]$ with $\Lambda=\sum_{p}\varepsilon_{p-1}\,e_{p}$, are the $\mathbb{R}^{+}$ transformations (6), with parameter $\varepsilon_{0}$, and the higher-form gauge transformations (7). The element $-1\in\mathrm{O}(1)$ reverses the odd generators: $(-1)^{F_{L}}$ is the $\mathbb{Z}_{2}$ grading of $\mathfrak{g}$, and the global form of the gauge group enters only through it.

The brackets (65) are not independent. We split the generators as

$$\mathfrak{g}=\mathfrak{b}\oplus V\oplus\mathfrak{b}^{*}\,,\qquad\mathfrak{b}={\rm span}\{e_{1},e_{3}\}\,,\quad V={\rm span}\{e_{0},e_{2},\dots,e_{10}\}\,,\quad\mathfrak{b}^{*}={\rm span}\{e_{9},e_{7}\}\,.$$

Here $\mathfrak{b}$ is a Lie algebra, $[e_{1},e_{3}]=e_{3}$; $V$ is spanned by the odd RR generators and carries the Mukai pairing; and $\mathfrak{b}^{*}$ is dual to $\mathfrak{b}$ under (66). The independent data are the action of $\mathfrak{b}$ on $V$, given by the first line of (65), and the Mukai pairing, which this action preserves. The generator $e_{1}$ multiplies $e_{p}$ by $-w_{p}$, and $e_{3}$ maps each RR generator to the next one along the chain

$$e_{0}\to e_{2}\to e_{4}\to e_{6}\to e_{8}\to e_{10}\to 0\,.$$

All other brackets follow from the invariance of the pairing. Those of $\mathfrak{b}$ with $\mathfrak{b}^{*}$ are the coadjoint action, $\langle[x,\xi],y\rangle=-\langle\xi,[x,y]\rangle$ for $x,y\in\mathfrak{b}$ and $\xi\in\mathfrak{b}^{*}$:

$$[e_{1},e_{7}]=-e_{7}\,,\qquad[e_{3},e_{7}]=\tfrac{1}{2}\,e_{9}\,,\qquad[e_{1},e_{9}]=[e_{3},e_{9}]=0\,.$$

Those of two RR generators have no component along $V$, so that $V$ is abelian, and take values in $\mathfrak{b}^{*}$:

$$[v,v^{\prime}]=\tfrac{1}{2}\,\langle v,[v^{\prime},e_{1}]\rangle\,e_{9}+\langle v,[v^{\prime},e_{3}]\rangle\,e_{7}\,,\qquad v,v^{\prime}\in V\,.$$

Together, (70) and (71) give the last two lines of (65): the RR terms in the Gauss laws of $A_{7}$ and $A_{9}$ follow from the first line. The superalgebra $\mathfrak{g}$ is therefore determined by the $\mathfrak{b}$-module $V$ and its invariant pairing. In the terminology of Medina and Revoy, it is the double extension of $V$ by $\mathfrak{b}$ [81, 82, 83]; in particular, it is quadratic, as a Chern–Simons functional requires.

The weights enter only through the conditions (8), which are those for $\mathfrak{b}$ to act on $V$ and preserve the pairing. These conditions fix the weights up to an overall factor, the normalization of $e_{1}$. Since $[e_{1},e_{3}]=e_{3}$, each step of (69) lowers the weight by one, and the invariance of $\langle e_{0},e_{10}\rangle$ requires $w_{0}+w_{10}=0$. Hence $w_{2k}=\frac{5-2k}{2}$. In massless type IIA, the chain runs from $e_{2}$ to $e_{8}$. The generators $e_{0}$ and $e_{10}$ extend it at its two ends. The new step, $[e_{3},e_{0}]=-e_{2}$, is the Stückelberg coupling, the algebraic counterpart of the fundamental strings created when a D0-brane crosses a D8-brane [84, 85]. Since no weight vanishes, $V$ splits into its parts of positive and negative weight, $V=V_{+}\oplus V_{-}$, with $V_{+}={\rm span}\{e_{0},e_{2},e_{4}\}$ and $V_{-}={\rm span}\{e_{6},e_{8},e_{10}\}$. They hold the RR field strengths $F_{0}$, $F_{2}$ and $F_{4}$ of Romans’ theory and their duals, as in the democratic formulation [5]. The Mukai pairing relates $V_{+}$ to $V_{-}$, and $e_{3}$ preserves $V_{-}$ but not $V_{+}$, since it maps $e_{4}$ to $e_{6}$.

The structure of $\mathfrak{g}$ also explains why the reduction of Sec. 3 works. The magnetic fields are the fields along $\mathfrak{a}=V_{-}\oplus\mathfrak{b}^{*}={\rm span}\{e_{6},\dots,e_{10}\}$. This subspace is Lagrangian, i.e. it contains exactly one generator of each pair. It is also abelian, and it is an ideal. Since $\mathfrak{a}$ is Lagrangian and abelian, the bulk term is linear in the magnetic fields, which therefore act as Lagrange multipliers, as in (15). Since $\mathfrak{a}$ is an ideal, the constraints they impose, (21), are the flatness conditions of the quotient $\mathfrak{g}/\mathfrak{a}\cong\mathfrak{b}\ltimes V_{+}$. This is the algebra of Romans’ potentials: $e_{1}$ acts by the weights, and $e_{3}$ along $e_{0}\to e_{2}\to e_{4}$. The constraints are therefore solved locally by pure-gauge configurations, whose gauge parameters are the potentials of Romans’ theory (Secs. 3.2 and 3.3).

Conversely, $\mathfrak{g}$ is determined by $\mathfrak{b}\ltimes V_{+}$ and one three-form on it. The pairing identifies $\mathfrak{a}$ with the dual of $\mathfrak{b}\ltimes V_{+}$, so that $\mathfrak{g}$ consists of $\mathfrak{b}\ltimes V_{+}$ and its dual, paired with each other. Besides the brackets of $\mathfrak{b}\ltimes V_{+}$ and its coadjoint action on the dual, $\mathfrak{g}$ has only $[e_{3},e_{4}]=-e_{6}$ and $[e_{4},e_{4}]=-e_{7}$, which take values in the dual. Both come from the three-form $\langle[e_{3},e_{4}],e_{4}\rangle$ on $\mathfrak{b}\ltimes V_{+}$, which is the cubic term $A_{3}A_{4}A_{4}$ of (24). In the language of Refs. [86, 87], $\mathfrak{g}$ is the $T^{*}$-extension of the algebra of Romans’ potentials by its Chern–Simons term. The double extension above builds $\mathfrak{g}$ from its RR part $V$; the $T^{*}$-extension builds it from the potentials of Romans’ theory.

Finally, $\mathfrak{g}$ has two scaling symmetries. Every bracket has the form $[e_{p},e_{q}]\propto e_{p+q-1}$, so that a rescaling $e_{p}\to\Omega^{d_{p}}e_{p}$ preserves all brackets if $d_{p}+d_{q}=d_{p+q-1}$. This condition has two independent solutions,

$$d_{p}=w_{p}\,,\qquad d_{p}=p-1\,,$$

which correspond to the two scaling symmetries of type IIA (Sec. 4.3). The first is generated by $e_{1}$ and preserves the pairing: it is the $\mathbb{R}^{+}$ gauge symmetry. The second is not generated by any element of $\mathfrak{g}$, and it multiplies the pairing, and hence $S_{\rm TFT}$, by $\Omega^{8}$, since $e_{p}$ and $e_{10-p}$ have total degree eight. In type IIA, it is the scaling $g\to\Omega^{2}g$, $F_{p}\to\Omega^{p-1}F_{p}$, which also multiplies the action by $\Omega^{8}$: it maps solutions to solutions, but it is not a symmetry of the action. It therefore has no counterpart among the gauge symmetries of $S_{\rm TFT}$.

### 6.2 The twist and other boundary conditions

The Chern–Simons functional (67) is a bulk term only. The boundary term (2) can be written in the same language, but it needs one more piece of data. The Hodge star maps a $p$-form to a $(10-p)$-form, whereas the pairing relates $e_{p}$ to $e_{10-p}$, so that $\langle\Psi,*\Psi\rangle$ contains no ten-form. A linear map $\mathcal{S}$ on $\mathfrak{g}$ is needed to compensate, and we call it the twist. With the twist

$$\mathcal{S}\,e_{1}=2\,e_{9}\,,\qquad\mathcal{S}\,e_{9}=\tfrac{1}{2}\,e_{1}\,,\qquad\mathcal{S}\,e_{3}=e_{7}\,,\qquad\mathcal{S}\,e_{7}=e_{3}\,,\qquad\mathcal{S}\,e_{2k}=(-1)^{k+1}\,e_{10-2k}\,,$$

and $*\mathcal{S}\,\Psi=\sum_{p}(*A_{p})\,\mathcal{S}\,e_{p}$, the boundary term (2) and the boundary conditions (18) become

$$S_{\rm b}=\frac{1}{4}\int_{M_{10}}\langle\Psi,*\mathcal{S}\,\Psi\rangle\,,\qquad\qquad*\mathcal{S}\,\Psi=-i\,\Psi\quad\text{on }M_{10}\,,$$

with $*\mathcal{S}\,\Psi=\Psi$ in Lorentzian signature. Together with (67), this gives $S_{\rm bTFT}$ in terms of $\Psi$ alone.

The twist is strongly constrained. First, the integrand of (74) must be a ten-form. Since $\mathfrak{g}$ has one generator in each degree, this requires $\mathcal{S}\,e_{p}=s_{p}\,e_{10-p}$. Second, the condition $*\mathcal{S}\,\Psi=-i\,\Psi$ contains ten equations, one for each $A_{p}$, and the two equations of a pair must agree, so that the condition selects half of the boundary values rather than none. This requires $(*\mathcal{S})^{2}=-1$ (and $+1$ in Lorentzian signature), that is, $s_{p}\,s_{10-p}=1$ for odd $p$ and $-1$ for even $p$; it is the condition on the coefficients of Sec. 2.2. Equivalently, $\mathcal{S}^{2}=+1$ on the NSNS generators and $-1$ on the RR generators: $\mathcal{S}^{2}$ is the parity automorphism of $\mathfrak{g}$, the action of $-1\in\mathrm{O}(1)$ (Sec. 6.1), and $(*\mathcal{S})^{2}=*^{2}\,\mathcal{S}^{2}=-1$ because $*^{2}$ is $-1$ on odd forms and $+1$ on even forms, opposite to $\mathcal{S}^{2}$. Third, the kinetic terms of the reduced action (24) are positive only if $s_{p}\,\langle e_{p},e_{10-p}\rangle>0$. The twist is therefore fixed up to one positive number for each of the five pairs: it exchanges each generator with its partner, with fixed signs. A constant $\mathbb{R}^{+}$ transformation and a rescaling of the metric remove two of these numbers (Sec. 2.2). The remaining three are couplings of the boundary theory, and (73) sets them to their type IIA values. The superalgebra $\mathfrak{g}$ does not fix these three couplings; in type IIA, supersymmetry does.

The twist determines the unbroken gauge symmetry. A constant gauge transformation preserves $S_{\rm b}$ only if it commutes with $\mathcal{S}$. Since $w_{10-p}=-w_{p}$, the twist anticommutes with the action of $e_{1}$, and an element $\lambda$ of $\mathrm{GL}(1,\mathbb{R})$ commutes with it only if $\lambda^{4w_{p}}=1$, that is, for $\lambda=\pm 1$. The breaking of $\mathrm{GL}(1,\mathbb{R})$ to $\mathrm{O}(1)$ thus follows from the form of the twist, and does not depend on the three couplings.

In our setup, the twisted condition on $M_{10}=\partial M_{11}$ fixes half of the boundary values by a twist map, which depends on the metric (in type IIB, also by a projection). Any boundary condition selects a Lagrangian subspace of the boundary values, with respect to the symplectic form defined by (17). A boundary of $M_{11}$ could instead carry a topological condition, which makes this choice by the algebra alone: a Dirichlet condition fixes the boundary value of one field of each pair and leaves that of its partner free. Let $\mathfrak{d}$ be the span of the generators whose boundary values are fixed, and $\mathfrak{d}^{*}$ that of their partners, so that $\mathfrak{g}=\mathfrak{d}\oplus\mathfrak{d}^{*}$. Then $\mathfrak{d}^{*}$ contains exactly one generator of each pair, that is, it is Lagrangian, $\mathfrak{d}^{*}=\mathfrak{l}$ with $\mathfrak{l}^{\perp}=\mathfrak{l}$, where ^(⟂) is the orthogonal complement with respect to the pairing (66). For the Dirichlet condition to be gauge invariant, $\mathfrak{l}$ must also be a subalgebra, as in Chern–Simons theory [88, 89, 90]. The condition then leaves no dynamics on the boundary. Of the $2^{5}$ graded Lagrangian subspaces, eighteen are subalgebras: the sixteen that contain $e_{7}$, and the two that contain $e_{3}$, $e_{6}$, $e_{8}$ and $e_{10}$. Only one of them is an ideal, the $\mathfrak{a}$ that underlies the reduction (Sec. 6.1).

In the language of the SymTFT [22, 91, 92, 93], $M_{10}$ with the twisted condition is a physical boundary, and a boundary with a topological condition is a symmetry boundary. Unlike in most SymTFT constructions, where the physical boundary supports a relative field theory that is specified separately, here the physical boundary condition follows from the local boundary term $S_{\rm b}$, and the boundary theory, including its action, is obtained by reduction. The two meet in the sandwich construction, in which $M_{11}=M_{10}\times[0,1]$ has the physical boundary at one end and a symmetry boundary at the other. Shrinking the interval leaves a theory on $M_{10}$ in which the fields along $\mathfrak{d}$ are fixed backgrounds and those along $\mathfrak{l}$ are summed over, so that different choices of $\mathfrak{l}$ give dual formulations, as in Poisson–Lie T-duality [89]. For the pair $(A_{0},A_{10})$, $e_{10}\in\mathfrak{l}$ fixes $A_{0}$ and makes $m$ a parameter, as in supergravity, whereas $e_{0}\in\mathfrak{l}$ fixes $A_{10}$ and sums over $m$, giving the nine-form formulation, in which D8-branes are electric sources. These are the two symmetry boundaries of the SymTFT of a $(-1)$-form symmetry [94] (Sec. 7). In the reduction of Sec. 3, which has no symmetry boundary, $m$ is instead varied (Sec. 4.4).

A boundary cannot carry both the twisted condition and a topological condition, since each already fixes half of the boundary values. The two can, however, be imposed on different pairs: the Dirichlet condition on some of them, which are dropped from $S_{\rm b}$, and the twisted condition on the others. For example, the Dirichlet condition $A_{0}=0$ on the pair $(A_{0},A_{10})$, with the twisted condition on the other pairs, gives massless type IIA (Sec. 4.4). In general, $\mathfrak{d}\oplus\mathfrak{d}^{*}$ is a proper subspace of $\mathfrak{g}$, and the boundary value of $\Psi$ lies in $\mathfrak{c}\cong\mathfrak{g}/\mathfrak{d}$, the span of all generators not in $\mathfrak{d}$. This subspace is coisotropic, $\mathfrak{c}^{\perp}=\mathfrak{d}^{*}\subset\mathfrak{c}$, and the twisted condition is imposed on $\mathfrak{c}/\mathfrak{c}^{\perp}\cong\mathfrak{g}/(\mathfrak{d}\oplus\mathfrak{d}^{*})$, as in the reduction of Courant algebroids [95]. As before, $\mathfrak{d}^{*}$ must be a subalgebra. For massless type IIA, $\mathfrak{d}^{*}={\rm span}\{e_{10}\}$. In type IIB [38], $\mathfrak{d}^{*}=\mathfrak{so}(2)$, and the Dirichlet condition leaves the boundary value of the $\mathfrak{so}(2)$ part of $A_{1}$ free. For $\mathfrak{d}=0$, no pair carries the Dirichlet condition, and this reduces to the twisted condition of this paper. For $\mathfrak{d}\oplus\mathfrak{d}^{*}=\mathfrak{g}$, every pair carries it, none is left for the twist, and the boundary is a symmetry boundary with $\mathfrak{l}=\mathfrak{d}^{*}$.

### 6.3 Relation to known structures

In ten dimensions, the algebra of the type IIA forms has been described on shell in several ways. We compare these descriptions with $\mathfrak{g}$, starting from the Bianchi identities, and end with the twisted condition.

On $M_{10}$, the Maurer–Cartan equation of $\mathfrak{g}$ reduces to the Bianchi identities (40). The Chevalley–Eilenberg algebra of $\mathfrak{g}$ is therefore the free differential algebra of democratic massive type IIA [5, 55], in the $L_{\infty}$ language of Refs. [96, 97, 98], up to the eleven-form relation discussed below, with the dilaton included through $A_{1}$ and $A_{9}$.

In the doubled formalism of Refs. [43, 44] (see also Ref. [28]), the field strengths are collected in a superalgebra-valued form $\mathcal{G}$, in which each potential has a dual partner, and the field equations are imposed as the twisted self-duality constraint $*\mathcal{G}=\mathcal{S}\,\mathcal{G}$. For massive type IIA, Ref. [44] gives

$$\mathcal{G}=\tfrac{1}{2}\,{\rm d}\phi\,H+m\,e^{\frac{5}{4}\phi}\,Y+e^{\frac{3}{4}\phi}F_{2}\,W_{1}+e^{-\frac{1}{2}\phi}H_{3}\,V^{1}+\cdots\,.$$

On the solution (39), with ${\cal V}=e^{\phi/2}$, this coincides with $\Psi$. In our action, the Maurer–Cartan equation of $\mathcal{G}$ is the set of bulk Gauss laws, and the constraint $*\mathcal{G}=\mathcal{S}\,\mathcal{G}$ is the boundary condition (18). The twist is not an automorphism of $\mathfrak{g}$: for instance, $\mathcal{S}[e_{1},e_{3}]=e_{7}$, whereas $[\mathcal{S}e_{1},\mathcal{S}e_{3}]=2[e_{9},e_{7}]=0$.

After a rescaling of the generators, the brackets of Ref. [44] are brackets of $\mathfrak{g}$, with $(e_{0},e_{1},e_{2},e_{3},e_{4})\leftrightarrow(Y,H,W_{1},V^{1},V)$ and $(e_{6},e_{7},e_{8},e_{9},e_{10})\leftrightarrow(\widetilde{V},\widetilde{V}_{1},\widetilde{W}^{1},\widetilde{H},\widetilde{Y})$. The superalgebra $\mathfrak{g}$ has two more brackets, both in the first line of (65): $[e_{1},e_{10}]$, which gives $A_{10}$ its $\mathbb{R}^{+}$ weight, and $[e_{3},e_{8}]=-e_{10}$, the last step of (69). Both enter only the Gauss law ${\rm D}A_{10}=A_{3}A_{8}$, an eleven-form, and are therefore invisible in ten dimensions. Ref. [44] does not give the first and includes the second only above ten dimensions, but the Jacobi identity requires both, with the coefficients of (65). It also uses no invariant pairing, which our action requires. In Ref. [43], the massless superalgebra is presented as a deformation of $G\ltimes G^{*}$, with $G={\rm span}\{e_{1},\dots,e_{4}\}$ and $G^{*}={\rm span}\{e_{6},\dots,e_{9}\}$; this splitting differs from (68).

The relation missing from the free differential algebra, mentioned above, is the Gauss law of $A_{10}$: its Maurer–Cartan component, ${\rm d}F_{10}=H_{3}F_{8}$, is an eleven-form. In ten dimensions, the bracket $[e_{3},e_{8}]$ appears only in the gauge transformation of the nine-form [44, 55]. Reference [44] obtained it in this way, or by formally extending the Bianchi identities to eleven dimensions, and used it to derive the tension relation $T_{\rm D8}=T_{\rm F1}T_{\rm D6}/2\pi$ without T-duality. In our action, this Gauss law is the equation of motion of $A_{0}$ (Sec. 4.4), and it involves no new input. The cubic term $A_{3}A_{0}A_{8}$ of $S_{\rm TFT}$ appears in three Gauss laws, one for each of its fields:

$${\rm D}A_{2}=A_{3}A_{0}\,,\qquad{\rm D}A_{7}=A_{0}A_{8}+\cdots\,,\qquad{\rm D}A_{10}=A_{3}A_{8}\,.$$

On $M_{10}$, the first two are the Bianchi identities ${\rm d}F_{2}=F_{0}H_{3}$ and ${\rm d}H_{7}=F_{0}F_{8}+\cdots$ of massive type IIA, and they fix the third. In the abelian eleven-dimensional Chern–Simons theory of Ref. [29], the corresponding term is a twist of the differential by a background $H_{3}$; here, it is a bracket of the gauge algebra, and $H_{3}$ and $H_{7}$ are dynamical.

Borcherds superalgebras [45, 46] and tensor hierarchy algebras [47] organize the potentials rather than the field strengths. They place all the potentials and their duals in one algebra, graded by the form degree $q$. In $\mathfrak{g}$, the generator $e_{p}$ corresponds to a potential of degree $q=p-1$, so that $-1\leq q\leq 9$. The Borcherds superalgebra of type IIA (Sec. 4.2 of Ref. [46]) is generated by two simple roots, an odd one for $C_{1}$ and an even one for $B_{2}$, which correspond to $e_{2}$ and $e_{3}$. Its generators for $H_{7}$ and for the dual of the dilaton arise from repeated brackets of these, just as $[e_{4},e_{4}]$ and $[e_{3},[e_{4},e_{4}]]$ do in $\mathfrak{g}$. For $q>0$, the two algebras therefore appear to agree. The Borcherds superalgebra, however, is infinite-dimensional, and is cut off at $q=9$. In $\mathfrak{g}$, no cut-off is needed: the pairing gives each $e_{p}$ a partner $e_{10-p}$, so that $\mathfrak{g}$ has only ten generators. In addition, $\mathfrak{g}$ has a generator at $q=-1$, namely $e_{0}$. In tensor hierarchy algebras, this degree holds the embedding tensor, a deformation parameter; in $\mathfrak{g}$, it holds the Romans mass, as the value of the field $A_{0}$. In both kinds of algebras, the potentials of degrees $q$ and $8-q$ are dual to each other; in $\mathfrak{g}$, this duality is the pairing of $e_{p}$ with $e_{10-p}$.

The twisted condition, which is the twisted self-duality constraint of the doubled formalism [43, 44], also has counterparts in Chern–Simons theory and in linearized gravity. It is of the form $*A=EA$, with $E$ a generalized metric on the gauge algebra, which is the non-topological boundary condition of Chern–Simons theory in Ref. [89] and of its higher analogues [90]. A boundary term and a boundary condition of the form (74) also appear in the description of four-dimensional linearized gravity as edge modes of a five-dimensional topological theory [99]. There, the field takes values in the three-forms of $\mathbb{R}^{2,4}$, and the Hodge star of $\mathbb{R}^{2,4}$ plays the role of the twist. This map commutes with $\mathfrak{so}(2,4)$, so that the bilinear form of the boundary term is invariant under the whole algebra, like that of the bulk term. Here, the bilinear form of the boundary term is invariant only under $\mathrm{O}(1)$, and the broken $\mathbb{R}^{+}$ gives the dilaton.

## 7 Discussion

We have constructed an eleven-dimensional topological action $S_{\rm bTFT}=S_{\rm TFT}+S_{\rm b}$ for the dilaton and form-field sector of massive type IIA. The bulk term is fixed by the gauge superalgebra and its invariant pairing (Sec. 6). The gauge superalgebra is that of the doubled formalism [43, 44], completed by two brackets that are invisible in ten dimensions and give the Gauss law of degree eleven, the equation of motion of the Romans mass. The boundary term, the only place where the metric enters, breaks $\mathrm{GL}(1,\mathbb{R})$ to $\mathrm{O}(1)$, and the reduction to the boundary gives Romans’ action off shell, with the dilaton arising as an edge mode (Sec. 4). Globally, the holonomies of the flat connection are monodromies of the dilaton and of $(-1)^{F_{L}}$, and for nonzero Romans mass they are related to the D8-brane charges; the hypersurface dual to the $\mathrm{O}(1)$ holonomy can end on reflection seven-branes (Sec. 5).

The construction follows that of type IIB [38], with $\mathrm{GL}(1,\mathbb{R})\supset\mathrm{O}(1)$ in place of $\mathrm{SL}(2,\mathbb{R})\supset\mathrm{SO}(2)$, and differs from it in three respects. First, no field is paired with itself, so that the reduction gives an action rather than a pseudo-action. Second, the unbroken group is discrete, so that, unlike in type IIB, no Dirichlet condition is needed. Third, the zero-form $A_{0}$ makes the Romans mass a bulk field: its Gauss law is an eleven-form, whose integral is the equation of motion of $m$ (Sec. 4.4). The general structure, however, is the same. The boundary terms (17) give a symplectic form on the space of boundary values, the conditions (18) select a Lagrangian subspace, with $S_{\rm b}$ as its generating function, and other Lagrangian subspaces give other boundary theories for the same bulk, as in the SymTFT framework [88, 19, 22, 91, 92, 100, 30, 34, 35, 36, 37] (Sec. 6.2), with the difference that the physical boundary is fixed here by a local boundary term rather than by a separately given boundary theory. In this language, the pair $(A_{0},A_{10})$ has the form of the SymTFT of a $(-1)$-form symmetry, whose parameter is $m$ [94]; in holography, the Romans mass has been interpreted as the background of a $(-2)$-form symmetry of a three-dimensional dual [101].

So far, our analysis has been classical, and the most immediate next step is to quantize the theory, or at least to examine its quantum aspects. A first such aspect is the role of the bulk: the boundary theory obtained by the reduction still depends on the bulk configuration, through its Chern–Simons terms and holonomies (Secs. 4.1 and 5.1), and requiring the quantum bulk theory to be consistent, so that this dependence drops out of the boundary physics, should lead to quantization conditions. For the RR fluxes, these are expected to be those of twisted K-theory [102, 103, 104], with the boundary condition chosen accordingly, as in the eleven-dimensional Chern–Simons theory of Ref. [29]. Flux quantization should also restrict the holonomy. An $\mathbb{R}^{+}$ holonomy rescales the charges of a D-brane and of its magnetic dual by inverse factors, which is incompatible with integral charges. Only the $(-1)^{F_{L}}$ monodromy should then survive, as only $\mathrm{SL}(2,\mathbb{Z})$ monodromies do in type IIB, which leaves only $W_{0}(\gamma)=\pm 1$ in (60) (Sec. 5.2).

Several further directions seem natural. The first is the relation to type IIB in nine dimensions. On a circle, massive type IIA is T-dual to type IIB with a parabolic $\mathrm{SL}(2,\mathbb{R})$ monodromy [4, 105], and the Romans mass, which here enters through $A_{0}$, becomes there a holonomy of the flat $\mathrm{SL}(2,\mathbb{R})$ connection of Ref. [38]. Since T-duality mixes the form fields with the metric, relating the two bulk theories requires including gravity in the bulk. Such an extension would also be the natural setting in which to revisit the one-loop coupling $B_{2}\wedge X_{8}$, which involves the curvature and breaks the $\mathbb{R}^{+}$ symmetry (Sec. 4.2). The second is gauged supergravity. The pair $(A_{0},A_{10})$ suggests how its deformation parameters could enter the construction: as zero-forms in a representation of the duality group, paired with top forms, at the degree where tensor hierarchy algebras place the embedding tensor (Sec. 6.3). The scalar potential produced by the gauging would then arise as the potential term of Romans’ theory does here. We treat lower-dimensional maximal supergravities in a forthcoming paper [39]. Finally, gauging also the orientation-reversing $\mathbb{Z}_{2}$ of (44) would admit a non-orientable $M_{11}$, and with it the O8-planes of type I^(′) and the defects on which the corresponding gluing hypersurfaces end (Secs. 4.3 and 5.3). We return to these questions, and to branes in the eleven-dimensional bulk in general, in a forthcoming paper [42].

## Appendix A Conventions and Lorentzian signature

Wedge products are implicit, and the exterior derivative acts from the left, ${\rm d}(\alpha\beta)={\rm d}\alpha\,\beta+(-1)^{p}\alpha\,{\rm d}\beta$ for a $p$-form $\alpha$. The boundary $M_{10}=\partial M_{11}$ is oriented so that Stokes’ theorem reads $\int_{M_{11}}{\rm d}\omega=\int_{M_{10}}\omega$. The Hodge star of $M_{10}$ is defined by $\alpha*\beta=(\alpha,\beta)\,{\rm vol}$ for two $p$-forms, with $(\alpha,\beta)=\frac{1}{p!}\,\alpha_{\mu_{1}\cdots\mu_{p}}\beta^{\mu_{1}\cdots\mu_{p}}$ and ${\rm vol}$ the volume form of the metric. Then $\alpha*\beta=\beta*\alpha$, and on $p$-forms $*^{2}=(-1)^{p}$ in Euclidean signature and $*^{2}=(-1)^{p+1}$ in Lorentzian signature.

In Euclidean signature, with the weight $e^{-S_{\rm bTFT}}$ and real fields, $S_{\rm b}$ is positive definite, while $S_{\rm TFT}$ is imaginary. The boundary conditions (18) are then complex: for real electric fields, the boundary values (22) of the magnetic fields are imaginary. They are the saddle point of the Gaussian integral over the real boundary values of the magnetic fields. This is the sense in which the fields are complexified.

In Lorentzian signature, with the weight $e^{iS_{\rm bTFT}}$, the action is

$$S_{\rm bTFT}=\frac{1}{2}\int_{M_{11}}\Big\{\cdots\Big\}-\frac{1}{4}\int_{M_{10}}\Big\{\cdots\Big\}\,,$$

where the two brackets are those of (1) and (2). The decomposition (15)–(16) holds with $i$ replaced by $1$, and the boundary conditions are

$$*A_{1}=\tfrac{1}{2}\,A_{9}\,,\qquad*A_{3}=A_{7}\,,\qquad*A_{2k}=(-1)^{k+1}A_{10-2k}\,.$$

On them, the boundary term of (77) vanishes, and the reduced action is

$$S_{\rm bTFT}=-\int_{M_{10}}\Big[2\,A_{1}*A_{1}+\tfrac{1}{2}\,A_{3}*A_{3}+\tfrac{1}{2}\sum_{k=0}^{2}A_{2k}*A_{2k}\Big]-\tfrac{1}{2}\int_{M_{11}}A_{3}A_{4}A_{4}\,.$$

On the solution (25), (27), this is the Lorentzian form of (35), with the kinetic terms $-\frac{1}{2}\,{\rm d}\phi*{\rm d}\phi$ and $-\frac{1}{2}\,e^{w_{p}\phi}F_{p}*F_{p}$, and the Chern–Simons terms $-\frac{1}{2}\big[B_{2}\,{\rm d}C_{3}\,{\rm d}C_{3}+\frac{m}{3}\,B_{2}^{3}\,{\rm d}C_{3}+\frac{m^{2}}{20}\,B_{2}^{5}\big]$.

###### Acknowledgements.

This work was supported by the Brain Pool program (RS-2025-25457100) and the Individual Basic Research program (RS-2025-00564305) of the National Research Foundation of Korea (NRF), funded by the Ministry of Science and ICT (MSIT).
