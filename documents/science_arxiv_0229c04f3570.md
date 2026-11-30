---
url: https://arxiv.org/abs/2611.14967v1
published: 2026-11-11T03:26:28+00:00
source: arxiv
domain: science
license: CC-BY-4.0
---

# Local enhancement of finite-strength code preparation: recoverability and Wilson coherence

Stabilizer measurements provide a direct route to preparing quantum error-correcting codes and long-range entangled states. In realistic implementations, however, finite measurement strength can coherently deform the encoding map away from the projective limit. Certain nonlocal signatures associated with long-range order can survive such a deformation, but this alone does not guarantee that the resulting state protects encoded quantum information. We show that, at fixed strength, local logical leakage obstructs asymptotically faithful recovery; along logical operators’ supports, its accumulation forces the relevant measurement strength to grow logarithmically with code distance. We then prove that this obstruction can be removed locally: for fixed toric registers under sufficiently weak local-stochastic errors, enhancing only a vanishing fraction of checks near selected logical supports restores recovery while the bulk remains at finite measurement strength. With recoverability restored, we prove a further dimensional distinction in logical operations. In the strict three-dimensional deconfined phase, suitable enhanced tubes restore the equivalence of macroscopically separated representatives, so either representative asymptotically implements the same controlled logical action on a fixed encoding. In two dimensions, recoverability alone does not restore this equivalence: the representatives can remain inequivalent even when both associated encodings are recoverable.

## I Introduction

Stabilizer measurements provide a direct way to prepare quantum error-correcting codes by imposing commuting constraints on a many-body state [1, 2]. Preparing topological order from a product state by bounded local unitary dynamics requires a time that grows with system size [3]. Measurements and classical feed-forward can instead prepare such states with constant quantum depth [4, 5], with constructions extending to a broad range of topological orders [6, 7]. A toric-code implementation using mid-circuit measurements and feed-forward has also been demonstrated experimentally [8]. In the ideal code space, the measured constraints both protect information against local errors and make different physical representatives of a logical operator act identically.

In practice, imperfect control of the system–ancilla interaction can produce deviations from the intended projective measurement [9, 10]. We describe such deviations through finite-strength measurement operators that retain coherent amplitudes across different check sectors and thereby deform the encoding map itself [11, 12]. In many-body states, such measurements can drive phase transitions [10, 13, 14, 15, 16] yet preserve long-range entanglement, including in a three-dimensional toric code [10, 17]. Finite-strength protocols can nevertheless retain long-range entanglement, including in a three-dimensional toric code [10, 17]. For the all-plus branch, the corresponding ferromagnetic $\mathbb{Z}_{2}$ gauge theory has an area law at every finite strength in two dimensions but a finite-strength deconfined perimeter-law regime in three dimensions [18, 19, 20, 21]. Yet the survival of these nonlocal signatures or of bulk order does not by itself show that the prepared state is a useful quantum code, which must protect an unknown input and keep its logical representatives equivalent. We ask whether both operational requirements are governed by the same bulk order when stabilizer measurements are only approximate.

Approximate quantum error correction (AQEC) relates recoverability to logical information leaked to the noise environment [22, 23, 24]. Local correctability and subsystem variance connect protection to code geometry and complexity [25, 26], while studies of noisy topological phases relate quantum-memory stability to mixed-state order and reversibility [27, 28, 29]. Finite-strength preparation can obstruct recovery [30] and make the encoding depend on the chosen logical representative [12]. Inspired by earlier work on quasi-locally dressed and locally error-corrected Wilson observables [31, 32], we ask whether AQEC recoverability can similarly be restored through spatially selective control: can measurement accuracy be concentrated near selected logical supports while the bulk remains at fixed finite strength? If such selective control is sufficient, how must its strength and spatial extent scale with code size? Even then, a second question remains: does the same local control make macroscopically separated representatives act identically on a fixed encoded state, or does their equivalence require an additional condition on the intervening bulk?

Figure 1: Logical structure of the results. (a) Local errors reveal selected logical information in general CSS encodings. Along toric representatives, accumulated leakage makes logarithmic measurement strength necessary. (b) Strengthening nearby checks restores AQEC at low noise and sufficient width. (c) Once both encodings are recoverable, their representative equivalence still depends on the bulk: the Wilson overlap vanishes in 2D with macroscopic unenhanced fillings, whereas sufficiently enhanced tubes restore it to one in the strict 3D deconfined phase.

We identify a local source of logical leakage in the conditioned Calderbank–Shor–Steane (CSS) encodings [Fig. 1(a)]. A single-qubit $X$ error on a selected toric support reverses only $O(1)$ measured checks. At finite strength, each logical-basis codeword has a nonzero overlap with its error image, with a sign set by the logical input. This makes logical inputs locally distinguishable and allows independent noise to transfer information to the environment. At a fixed nonzero error rate, the leakage persists as the code grows if the incident strengths remain bounded, even in the three-dimensional deconfined phase. The same mechanism leaves nonzero leakage per selected logical qubit in CSS quantum low-density parity-check (qLDPC) encodings at uniformly bounded strength. Along a straight toric representative, $d$ local signals can retain finite collective leakage even when each vanishes, requiring the common incident-check strength to grow at least logarithmically with ideal code distance $d$ (Theorem 1 and Corollary 1).

We prove that enhancing neighborhoods of selected logical representatives restores recovery while the bulk remains at fixed finite strength [Fig. 1(b)]. Increasing the measurement strength of the enhanced checks suppresses error overlaps whenever their syndrome enters the protected region, while increasing its width forces any logical crossing that leaves no protected syndrome to involve a larger support. Under sufficiently weak local-stochastic noise, without assuming independent error locations, these two mechanisms give entanglement fidelity approaching one for a fixed logical register. For straight toric representatives, enhancement strength $O(\log d)$ suffices, with widths $O(\log d)$ in two dimensions and $O(\sqrt{\log d})$ in three; both constructions use $O(d\log d)$ enhanced checks, a vanishing fraction of the total. For CSS codes with good linear confinement, the sufficient width is reduced to $O(\log\log U)$, where $U$ is the union size of the selected supports. The toric logarithmic strength matches the independent-noise lower bound in order, while the recovery construction requires no bulk phase condition (Theorem 2; Corollary 2).

With recoverability established, we compare two straight, parallel, macroscopically separated representatives of the same toric logical class in the same enhanced preparation [Fig. 1(c)]. Their equivalence is measured by the Wilson overlap $w=\langle Z^{\ell_{1}}Z^{\ell_{2}}\rangle$, which tests whether the two physical strings act the same on a fixed encoding. In two dimensions, both fillings relating the strings retain macroscopic unenhanced area, so finite-strength factors accumulate and force $w\to 0$, even with projective strips. In the strict three-dimensional deconfined phase, full enhanced tubes suppress the dual obstructions that distinguish the representatives; logarithmic radius and strength suffice to give $w\to 1$. The same overlap directly quantifies logical action: substituting one representative for the other in an ideal controlled operation incurs the exact operator-norm error $\sqrt{2(1-w)}$. Thus recoverability and coherent representative equivalence are distinct requirements (Theorem 3; Corollary 4).

Two implications follow for code preparation and logical control:

- Preparation accuracy can be concentrated near selected logical supports.For the stated toric protocols, strengthening a vanishing fraction of checks suffices for recovery at fixed logical-register size. The required accuracy scales with accumulated local leakage, rather than the location of a bulk phase boundary.

- Local enhancement and three-dimensional deconfinement jointly restore representative equivalence. Once local enhancement establishes recoverability, sufficiently strong full tubes in the three-dimensional deconfined phase also restore representative equivalence. The two-dimensional comparison shows that recoverability alone does not ensure this agreement.

## II Results

We first identify the leakage that the enhanced checks must suppress, then bound the strength and width needed for recovery. With recoverability established, we compare the coherent actions of distant representatives.

Figure 2: Finite-strength measurement, logical representatives, and Wilson laws. (a) Ancilla-assisted measurement of a plaquette check $B_{p}$. All-plus postselection over the commuting checks prepares $\lvert\psi_{\beta}\rangle$ from $\lvert+\rangle^{\otimes n}$ [10, 30]. (b) Homologous logical strings bound a filling $S$, with $C=\partial S$ and $W(C)=Z^{\ell_{1}}Z^{\ell_{2}}$. Their squared state fidelity $F_{\mathrm{rep}}$ tests representative equivalence. (c) At uniform strength, 2D has an area law for every fixed $0<\beta<\infty$, whereas 3D undergoes an area-to-perimeter transition at finite $\beta_{c}$ [20, 21, 33]. Here $A$ and $P$ denote filling area and boundary length. The displayed laws give leading large-loop scaling away from criticality. A bare perimeter law still allows $F_{\mathrm{rep}}\to 0$ for growing, macroscopically separated strings and does not by itself restore their equivalence.

### Background: finite-strength preparation and logical representatives

Consider a Calderbank–Shor–Steane (CSS) code on $n$ physical qubits, with $X$ checks $A_{\mu}=X^{a_{\mu}}$ and measured $Z$ checks $B_{j}=Z^{h_{j}}$ satisfying $[A_{\mu},B_{j}]=0$ [34, 35]. The vectors $h_{j}$ are the rows of the binary matrix $H_{Z}$; all checks are unsigned, and redundant checks are allowed. For the edge-qubit toric codes, $A_{v}$ is a vertex star and $B_{p}=\prod_{e\in\partial p}Z_{e}$ is a plaquette check [1, 2]. Starting from $|+\rangle^{\otimes n}$ fixes every $A_{\mu}=+1$. Measuring the commuting $B_{j}$ then imposes the remaining constraints. Finite-strength measurements replace these projective constraints by conditional filters [10, 30]; coherent deviations in syndrome extraction motivate studying this preparation error separately from subsequent noise [11, 12].

Figure 2(a) gives a circuit for one check. Prepare an ancilla in $|+\rangle_{a}$, apply $U_{j}(t_{j})=\exp[-it_{j}Z_{a}\otimes B_{j}]$, and measure $Y_{a}$ with result $s_{j}=\pm 1$. Here $t_{j}\in[0,\pi/4]$ is a dimensionless interaction angle. Taking the ancilla matrix element gives, up to a branch-global phase [9, 10, 30],

$$\displaystyle M_{j,s_{j}} \displaystyle=\frac{\cos t_{j}\,I+s_{j}\sin t_{j}\,B_{j}}{\sqrt{2}}=\frac{e^{s_{j}\beta_{j}B_{j}/2}}{\sqrt{2\cosh\beta_{j}}},$$

$$\displaystyle\tanh(\beta_{j}/2) \displaystyle=\tan t_{j},\qquad\tanh\beta_{j}=\sin(2t_{j}).$$

Thus $\beta_{j}=2\operatorname{artanh}(\tan t_{j})$ is the dimensionless filter strength. At $t_{j}=0$ ($\beta_{j}=0$), $M_{j,s_{j}}=I/\sqrt{2}$ and the readout carries no check information; at $t_{j}=\pi/4$ ($\beta_{j}\to\infty$), it becomes the projector $(I+s_{j}B_{j})/2$. At intermediate strength, the conditional operation preserves coherence between check sectors while changing their relative amplitudes. The exact ancilla contraction and its outcome probabilities are derived in Supplementary Note 1.

We condition throughout on the all-plus record, $s_{j}=+1$ for every measured check. Multiplying the commuting Kraus operators and normalizing gives

$$\displaystyle|\psi_{\beta}\rangle \displaystyle=\frac{\exp(\frac{1}{2}\sum_{j}\beta_{j}B_{j})|+\rangle^{\otimes n}}{\sqrt{Z_{\beta}}},$$

$$\displaystyle Z_{\beta} \displaystyle=\langle+|^{\otimes n}\exp\!\left(\sum_{j}\beta_{j}B_{j}\right)|+\rangle^{\otimes n},$$

$$\displaystyle p_{+} \displaystyle=\frac{Z_{\beta}}{\prod_{j}2\cosh\beta_{j}}.$$

Here $p_{+}$ is the probability of obtaining that record, and $\beta$ in subscripts abbreviates the full strength profile. This is a conditional pure-state preparation. Averaging over, or discarding, the readout instead defines a different quantum channel [10, 17]. We do not assume that a generic outcome record can be converted to this branch at no cost; Supplementary Note 1 gives the general-record state, the postselection probability including redundant checks, and the distinction from outcome averaging.

Choose $k$ ideal $Z$-logical representatives that are independent modulo the $Z$ stabilizers, and set $K=2^{k}$. They define an encoding $V_{\beta}:\mathcal{H}_{L}\to\mathcal{H}_{Q}$, where $L$ is the logical input register and $Q$ is the $n$-qubit physical system,

$$\displaystyle V_{\beta}|q\rangle_{L} \displaystyle=|q_{\beta}\rangle=Z^{\ell(q)}|\psi_{\beta}\rangle,$$

$$\displaystyle\ell(q) \displaystyle=\bigoplus_{a=1}^{k}q_{a}\ell_{a},\qquad q\in\mathbb{F}_{2}^{k}.$$

Here $|q\rangle_{L}$ is an abstract logical basis state and $|q_{\beta}\rangle$ is its physical codeword. Complementary physical logical $X$ operators distinguish these codewords, so $V_{\beta}^{\dagger}V_{\beta}=I_{K}$. Postselection has input-independent success probability, including for reference-entangled inputs (Appendix and Supplementary Note 1). Write $P_{\beta}=V_{\beta}V_{\beta}^{\dagger}$. The register can contain some or all ideal logical qubits; $d$ denotes the ideal code distance, not an exact distance of the imperfect subspace. In the toric examples, qubits lie on edges of a periodic square or cubic lattice and the measured checks are plaquette boundaries. Here $d=L$, the torus side length.

The focus on the $B_{j}$ sector follows from the asymmetry of this preparation. Every $A_{\mu}$ remains an exact stabilizer of the entire encoded subspace: it stabilizes the initial state and commutes with both the filter and the chosen logical $Z$ operators. In the toric language, the gauge charges remain absent while plaquette fluxes fluctuate, as in the finite-strength measurement construction of Ref. [10]. More strongly, the filtered encoding retains exact correction of any set of pure $Z$ errors whose pairwise differences have weight below the ideal $Z$ distance $d_{Z}$. Supplementary Note 1, “Why the $B_{j}$ sector is the relevant recovery problem,” proves this statement from the Knill–Laflamme condition [36]; it does not require the $B_{j}$ to be sharp. Physical $X$ errors, by contrast, anticommute with the weakened $B_{j}$ checks and acquire the residual logical overlaps studied below. We therefore analyze the quantum recovery problem for subsequent $X$ noise. This sector-specific recovery problem concerns arbitrary encoded quantum inputs, including their entanglement with a reference.

The Born weights of Eq. (2) define a classical multispin model for any CSS code in this construction, with the generalized Ising form of Ref. [18]. For a computational-basis configuration $s\in\mathbb{F}_{2}^{n}$, its action and probability measure are

$$\displaystyle\mathcal{S}_{\beta}(s) \displaystyle=-\sum_{j}\beta_{j}(-1)^{(H_{Z}s)_{j}},$$

$$\displaystyle\pi_{\beta}(s) \displaystyle=\frac{e^{-\mathcal{S}_{\beta}(s)}}{\sum_{s^{\prime}}e^{-\mathcal{S}_{\beta}(s^{\prime})}}.$$

Diagonal quantum expectations equal averages in this measure. For toric codes, each check eigenvalue is the plaquette product $\prod_{e\in\partial p}(-1)^{s_{e}}$, so $\mathcal{S}_{\beta}$ is the ferromagnetic $\mathbb{Z}_{2}$ Wilson action on the square or cubic lattice. The fixed all-plus branch introduces no measurement-record disorder.

Two representatives $\ell,\ell^{\prime}$ of one logical class differ by a check product $W=Z^{c}$, with $c=\ell\oplus\ell^{\prime}\in\operatorname{im}H_{Z}^{T}$. Their difference on the prepared state satisfies

$$\|(Z^{\ell}-Z^{\ell^{\prime}})|\psi_{\beta}\rangle\|^{2}=2(1-\langle W\rangle_{\beta}).$$

The states $|\phi_{1}\rangle=Z^{\ell}|\psi_{\beta}\rangle$ and $|\phi_{2}\rangle=Z^{\ell^{\prime}}|\psi_{\beta}\rangle$ therefore have squared fidelity $F_{\rm rep}=|\langle W\rangle_{\beta}|^{2}$ [Fig. 2(b)]. Expanding each check weight gives the exact general-code expression

$$\langle W\rangle_{\beta}=\frac{\displaystyle\sum_{\begin{subarray}{c}a\\ H_{Z}^{T}a=c\end{subarray}}\quad\prod_{j:a_{j}=1}\tanh\beta_{j}}{\displaystyle\sum_{\begin{subarray}{c}a\\ H_{Z}^{T}a=0\end{subarray}}\quad\prod_{j:a_{j}=1}\tanh\beta_{j}}.$$

Here $a$ selects a binary subset of measured checks. The numerator weights every check product implementing the change of representative; the denominator accounts for relations among the checks.

For the two-dimensional toric code, the support of $c$ forms a boundary $C$. The only closed plaquette sets on the torus are the empty set and the full lattice. A filling of $A$ plaquettes has a unique complementary filling of $L^{2}-A$ plaquettes. At uniform strength, Eq. (6) reduces to the finite-torus expression [37, Eq. (65)]

$$\langle W(C)\rangle_{\beta}=\frac{(\tanh\beta)^{A}+(\tanh\beta)^{L^{2}-A}}{1+(\tanh\beta)^{L^{2}}}.$$

As both fillings grow, $-\log\langle W(C)\rangle_{\beta}$ equals $-\log(\tanh\beta)$ times the smaller area, up to a bounded correction. This area coefficient is positive at every fixed $0<\beta<\infty$; there is no finite-strength deconfined phase.

In three dimensions, closed plaquette surfaces include cube boundaries and noncontractible surfaces. At uniform strength, summing over all plaquette sets $S$ on the cubic torus gives

$$\langle W(C)\rangle_{\beta}=\frac{\displaystyle\sum_{S:\,\partial S=C}(\tanh\beta)^{|S|}}{\displaystyle\sum_{S:\,\partial S=0}(\tanh\beta)^{|S|}},$$

where $|S|$ counts the plaquettes in $S$. The local cube constraints force plaquette defects into closed loops on the dual lattice. At sufficiently large strength these loops are dilute, and their linking with $C$ produces a perimeter law. For large rectangular loops of fixed aspect ratio in the thermodynamic limit, the two phases satisfy $-\log\langle W(C)\rangle_{\beta}\sim\sigma_{\beta}A(C)$ for $0<\beta<\beta_{c}$ and $-\log\langle W(C)\rangle_{\beta}\sim\tau_{\beta}|C|$ for $\beta>\beta_{c}$, with positive coefficients and a finite $\beta_{c}$ [Fig. 2(c)] [20, 21, 33]. Here $A(C)$ is the enclosed area and $|C|$ the perimeter. A perimeter law slows the decay of $F_{\rm rep}$ but still allows it to vanish as the boundary grows. Deconfinement therefore does not by itself restore representative equivalence, or establish recovery of a chosen encoding after noise. Appendix and Supplementary Notes 1 and 4 give the gauge mapping, the loop conditions for these asymptotic laws, and the finite-torus estimates used below.

Figure 3: AQEC framework and local logical leakage. (a) A logical input $L$ is maximally entangled with a reference $R$, encoded by $V_{\beta}$, and subjected to noise $\mathcal{N}$. Recovery $\mathcal{R}$ acts on the physical output $Q$. The normalized error-overlap matrix $\Lambda+B$ describes the joint reference–environment state, whereas $\Lambda$ retains its logical average; $T$ denotes the full transpose. The AQEC relative entropy measures correlations between $R$ and the noise environment $E$. (b) A single-edge error $X_{e}$ on a selected toric logical support reverses its incident plaquettes. Opposite logical parities give the reduced states $\rho_{e}^{\pm}$ and the single-edge subsystem variance shown. The leakage bounds assume independent $X$ flips with fixed $0<p<1$. At uniform finite strength, $\kappa_{\beta}(e)\geq e^{-s\beta}>0$, with $s=2$ in 2D (shown) and $s=4$ in 3D, so this local obstruction persists as the code grows.

### II.1 Local logical leakage at finite measurement strength

We characterize recovery through the logical information transferred to the noise environment [30]. For the encoding $V_{\beta}$ in Eq. (3), consider the physical noise channel

$$\mathcal{N}(\rho)=\sum_{x\subseteq[n]}P(x)X_{x}\rho X_{x},\qquad X_{x}=\prod_{e\in x}X_{e}.$$

Throughout this subsection, the flips are independent, with $P(x)=p^{|x|}(1-p)^{n-|x|}$ and fixed $0<p<1$. Writing its Kraus operators as $E_{x}=\sqrt{P(x)}X_{x}$, the overlaps between corrupted code states form the normalized Knill–Laflamme matrices [36, 30],

$$\displaystyle(\Lambda+B)_{xy,qq^{\prime}} \displaystyle=\frac{1}{K}\langle q_{\beta}|E_{x}^{\dagger}E_{y}|q^{\prime}_{\beta}\rangle,$$

$$\displaystyle\Lambda_{xy,qq^{\prime}} \displaystyle=\frac{\delta_{qq^{\prime}}}{K^{2}}\sum_{u}\langle u_{\beta}|E_{x}^{\dagger}E_{y}|u_{\beta}\rangle.$$

Here $x,y$ label error branches and $q,q^{\prime}$ label logical inputs, with rows indexed by $(q,x)$ and columns by $(q^{\prime},y)$. The matrix $\Lambda$ retains the logical average, while $B$ records the dependence on the encoded state. Exact correction is possible precisely when $B=0$.

For a logical input maximally entangled with a reference $R$, the same matrices describe correlations with the noise environment $E$ [Fig. 3(a)]: $\Lambda+B=\rho_{RE}^{T}$ and $\Lambda=(I_{R}/K\otimes\rho_{E})^{T}$, where $T$ denotes the full transpose in the chosen basis. The AQEC relative entropy and the trace-norm deviation therefore measure the remaining correlations between $R$ and $E$:

$$\displaystyle D_{\mathrm{AQEC}} \displaystyle=D(\Lambda+B\|\Lambda)=I(R:E),$$

$$\displaystyle\varepsilon \displaystyle=\frac{1}{2}\|B\|_{1}=\frac{1}{2}\left\|\rho_{RE}-\frac{I_{R}}{K}\otimes\rho_{E}\right\|_{1}.$$

At fixed register size $k$, vanishing $D_{\mathrm{AQEC}}$ or $\|B\|_{1}$ is equivalent to $F_{e}^{\star}\to 1$, where $F_{e}^{\star}$ is the optimal squared entanglement fidelity for recovery of the whole register [22, 24, 38, 39]. Recovery acts on the physical output and has no access to $E$. Its definition and quantitative bounds are given in Appendix.

The prepared code can also reveal logical information through a local measurement before noise acts. For a physical region $A$, this dependence is measured by the subsystem variance [26],

$$\varepsilon_{\mathrm{SV}}(A)=\max_{\rho_{L}}\left\|\operatorname{Tr}_{A^{c}}\!\left(V_{\beta}\rho_{L}V_{\beta}^{\dagger}-\frac{P_{\beta}}{K}\right)\right\|_{1}.$$

The maximization includes all logical states, including coherent superpositions, and $P_{\beta}/K$ is the maximally mixed code state. Here $\|\cdot\|_{1}$ is the full trace norm. Thus $\varepsilon_{\mathrm{SV}}(A)=0$ means that every encoded state has the same marginal on $A$; no measurement confined to that region can distinguish logical inputs. This is a property of the prepared subspace, while $D_{\mathrm{AQEC}}$ also depends on the noise channel.

For the encoding prepared at finite strength, both quantities are controlled by the residual overlap of physical errors. Let $\sigma(x)=\operatorname{supp}(H_{Z}x)$ be the syndrome of $x$ and $g(x)=(|x\cap\ell_{a}|\bmod 2)_{a=1}^{k}$ its parity on the selected representatives. The exact logical sectors give

$$\displaystyle\langle q_{\beta}|X_{x}|q^{\prime}_{\beta}\rangle \displaystyle=\delta_{qq^{\prime}}\chi_{q}(x)\kappa_{\beta}(x),$$

$$\displaystyle\kappa_{\beta}(x) \displaystyle=\langle\psi_{\beta}|X_{x}|\psi_{\beta}\rangle,\qquad\chi_{q}(x)=(-1)^{q\cdot g(x)}.$$

For $g(x)\neq 0$, the sign distinguishes logical inputs. A single edge on a toric logical string already has this property [Fig. 3(b)]: opposite logical parities give reduced states $\rho_{e}^{\pm}=(I\pm\kappa_{\beta}(e)X_{e})/2$. In a dilation of the independent noise channel, the environment qubit associated with this edge has the same diagonal probabilities $1-p,p$ for both inputs, but opposite off-diagonal elements $\pm\sqrt{p(1-p)}\,\kappa_{\beta}(e)$. Logical information is therefore carried by environment coherences even though the error probabilities are input-independent. Since $X_{e}$ reverses only finitely many checks, this dependence survives at fixed finite strength as the code grows, including in the three-dimensional Wilson perimeter-law regime. A longer representative also exposes more sites carrying the same logical parity. The following bounds quantify both the information revealed at one site and its accumulation along the selected support.

###### Theorem 1 (Local leakage and its accumulation).

For the encoding in Eq. (3) with nonnegative measurement strengths, any site with $g(e)\neq 0$ obeys

$$\varepsilon_{\mathrm{SV}}(\{e\})\geq\kappa_{\beta}(e)\geq\exp\!\left[-\sum_{j\in\sigma(e)}\beta_{j}\right].$$

Under independent $X$ noise with fixed $0<p<1$,

$$\displaystyle\|B\|_{1} \displaystyle\geq 2\sqrt{p(1-p)}\,\kappa_{\beta}(e),$$

$$\displaystyle D_{\mathrm{AQEC}} \displaystyle\geq 2p(1-p)\kappa_{\beta}(e)^{2}.$$

If $M$ sites share the same nonzero logical parity, have pairwise disjoint syndrome supports of size $s$, and every check in these supports has strength $\beta$, then

$$D_{\mathrm{AQEC}}\geq\frac{2p(1-p)Me^{-2s\beta}}{1+2^{2s+2}p(1-p)Me^{-2s\beta}}.$$

The remaining strengths may be arbitrary and nonnegative. For straight toric representatives, $M=d$ and $s=2$ or $4$; at fixed $k$ and $p$, asymptotically faithful recovery requires $\beta-(\log d)/(2s)\to+\infty$.

The obstruction depends only on the checks reversed by the local error. Increasing measurements elsewhere cannot remove it while these incident strengths remain bounded [Fig. 3(b)]. In edge-qubit toric codes, a single edge reverses two plaquettes in two dimensions and four in three dimensions. For $g(e)\neq 0$, its subsystem variance equals $\kappa_{\beta}(e)$ exactly. At uniform strength and $L\geq 3$,

$$\displaystyle\kappa_{\beta}(e) \displaystyle=\frac{\operatorname{sech}^{2}\beta}{1+(\tanh\beta)^{L^{2}}} \displaystyle(2D),$$

$$\displaystyle e^{-4\beta}\leq\kappa_{\beta}(e) \displaystyle\leq\operatorname{sech}^{4}\beta \displaystyle(3D).$$

Both remain bounded away from zero at every fixed finite strength. The three-dimensional deconfined phase therefore retains a local recovery obstruction despite its perimeter-law Wilson correlations.

The same mechanism applies to CSS quantum low-density parity-check (qLDPC) encodings, where bounded check incidence takes the place of lattice geometry. Physical sites can be chosen that probe independent logical parities of the selected register. Their combined contribution leaves a finite leakage per logical qubit, even when the register grows.

###### Corollary 1.

Suppose each physical qubit belongs to at most $\Delta_{Z}$ measured checks and all strengths satisfy $\beta_{j}\leq\beta_{0}<\infty$, uniformly in size. For any nonempty selected register and fixed independent noise rate $0<p<1$,

$$\displaystyle\frac{D_{\mathrm{AQEC}}}{k} \displaystyle\geq 2p(1-p)e^{-2\Delta_{Z}\beta_{0}},$$

$$\displaystyle 1-F_{e}^{\star} \displaystyle\geq\frac{p(1-p)}{4}e^{-2\Delta_{Z}\beta_{0}}.$$

This result shows the fixed-strength obstruction for genral CSS qLDPC encodings. Increasing the ideal distance therefore cannot compensate for uniformly bounded preparation strength under fixed nonzero noise. The infidelity bound concerns recovery of the entire selected register and remains uniform in $k$. The entropy-density bound further shows that the obstruction cannot be diluted by storing more logical qubits.

Even when the preparation strength grows, suppressing each local signal separately need not suppress their combined information. For example, in two dimensions $\beta=\frac{1}{4}\log L$ gives $\max_{e}\varepsilon_{\mathrm{SV}}(\{e\})\sim 4/\sqrt{L}\to 0$, while Eq. (16) leaves $D_{\mathrm{AQEC}}\geq 2p(1-p)/[1+64p(1-p)]>0$. Thus every single-qubit marginal can become independent of the logical input in the limit, while the noise environment retains a finite amount of logical information.

For straight toric strings, the number of such signals is $M=d$. At fixed $k$ and $p$, their total leakage can vanish only if

$$\beta-\tfrac{1}{4}\log d\to+\infty\quad(2D),\qquad\beta-\tfrac{1}{8}\log d\to+\infty\quad(3D).$$

The necessary strength concerns only checks incident on the selected string, suggesting that stronger preparation measurements can be concentrated near the chosen supports. Appendix and Supplementary Note 2 give the local and collective leakage derivations.

### II.2 Restoring recoverability by local measurement enhancement

Figure 4: Local enhancement suppresses logical leakage. Checks $\mathcal{P}_{r}$ in the shaded strip $R$ are prepared at strength $\beta_{R}$; the bulk remains at fixed $\beta$. Question marks indicate reduced logical information available to local noise. In the upper inset, stronger checks suppress the overlap of a short crossing $u$ with syndrome on two enhanced checks. In the lower inset, a longer crossing has syndrome only outside the enhanced region. Widening the region raises the minimum connected support size $M(r)$ of crossings with nonzero selected logical parity that remain silent inside, suppressing their contribution through $\lambda^{M(r)}$. Here $\lambda\leq\lambda_{0}<1$ accounts for noise strength and connected-support counting; colored dots denote syndrome checks.

The preceding result requires logarithmic measurement strength near a straight toric representative. Is the scaling $\beta\sim\log d$ also sufficient to make the AQEC relative entropy vanish? How large a neighborhood of the selected logical representatives must be strengthened? For a fixed logical register, logarithmic strengthening does suffice under sufficiently weak noise. Only a vanishing fraction of the toric checks need be enhanced; the required width is determined by the geometry of logical crossings.

We increase the preparation strength on a set of checks $\mathcal{P}_{r}$ surrounding the selected logical supports, with $r$ denoting the width of this neighborhood:

$$\beta_{j}=\begin{cases}\beta_{R},&j\in\mathcal{P}_{r},\\ \beta,&j\notin\mathcal{P}_{r},\end{cases}\qquad\beta_{R}\geq\beta\geq 0.$$

The bulk strength $\beta$ remains fixed and finite. Figure 4 illustrates the resulting preparation around a chosen representative. Stronger checks reduce the residual overlap of short error crossings with syndrome in $\mathcal{P}_{r}$. Increasing the width catches syndrome that would lie outside a narrower region. A crossing can still escape these checks, but in the geometries considered below it must then extend across a larger support. At low noise, these extended crossings make a small contribution to logical leakage.

The relevant size is $M(r)$, the smallest connected support of an error difference $u$ with nonzero selected logical parity, $g(u)\neq 0$, and no protected syndrome, $\sigma(u)\cap\mathcal{P}_{r}=\varnothing$. For a toric string, the parity condition is an odd intersection with the representative. The error may have syndrome outside $\mathcal{P}_{r}$. Connectedness is defined in the bounded-degree graph $G_{Z}$ joining qubits that share a measured check; we set $M(r)=\infty$ when no such support exists.

For correlated $X$ noise, we assume the local-stochastic bound [40]

$$\Pr[A\subseteq x]\leq\eta^{|A|}\quad\text{for every }A\subseteq[n].$$

There are at most $\mu^{m}$ connected supports of size $m$ through a given qubit, with $\mu$ fixed by the local check structure. Their contributions can be summed at sufficiently small $\eta$, with $\lambda=4\mu\sqrt{\eta}\leq\lambda_{0}$ for a fixed $0<\lambda_{0}<1$. The number of possible starting sites is controlled by the selected-support union $U=|\bigcup_{a}\ell_{a}|$. We can therefore bound leakage under the full physical noise channel by the sizes of crossings near this union, even though errors may occur throughout the code.

###### Theorem 2 (Recovery under finite-strength local enhancement).

For the preparation in Eq. (20) and noise satisfying Eq. (21) with $\lambda\leq\lambda_{0}<1$,

$$\displaystyle\|B\|_{1}\leq{} \displaystyle\exp\!\left[\frac{CU\lambda^{M(r)}}{1-\lambda}\right]-1$$

$$\displaystyle+4\sqrt{|\mathcal{P}_{r}|}\,e^{-\beta_{R}},$$

where $C$ depends only on the bounded local check structure and $\lambda^{\infty}=0$. The bound also holds for nonuniform protected strengths $\beta_{j}\geq\beta_{R}$ and finite, nonnegative exterior strengths. Projective enhancement removes the last term. For fixed $k$,

$$U\lambda^{M(r)}\longrightarrow 0,\qquad\sqrt{|\mathcal{P}_{r}|}\,e^{-\beta_{R}}\longrightarrow 0$$

are sufficient for $D_{\mathrm{AQEC}}\to 0$ and $F_{e}^{\star}\to 1$.

The two terms distinguish errors that evade the enhanced checks from the residual effect of checks measured at finite strength. The first includes crossings whose syndrome lies outside the protected region. The second follows by comparing the prepared state with its projection onto the enhanced-check sector; this projection is used only in the proof. No phase condition is imposed on the bulk. What matters for recovery is that the protected neighborhood intercepts short logical crossings and that its checks are sufficiently sharp. The bound guarantees the existence of recovery on the physical output; it does not prescribe a decoder confined to that neighborhood. The estimates are derived in Appendix and Supplementary Note 3.

| Encoding | Sufficient width $r$ | Sufficient strength $\beta_{R}$ | Fraction of enhanced checks $\vert \mathcal{P}_{r}\vert /N_{\rm chk}$ |
|---|---|---|---|
| 2D toric strip | $b_{2}\log d$ | $(\tfrac{1}{2}+\delta)\log d$ | $O(\log d/d)$ |
| 3D toric full tube | $b_{3}\sqrt{\log d}$ | $(\tfrac{1}{2}+\delta)\log d$ | $O(\log d/d^{2})$ |
| Good linear confinement | $O(\log\log U)$ | $(\tfrac{1}{2}+\delta)\log U$ | $\leq\min\!\left\{1,\dfrac{CU(\log U)^{\nu}}{N_{\rm chk}}\right\}$ |

Table 1: Sufficient resources for vanishing AQEC relative entropy at fixed logical-register size and uniformly low local-stochastic $X$ noise. All rows use finite enhancement strength with $\delta>0$. The toric width coefficients $b_{2},b_{3}$ are sufficiently large, and $d=L$ is the ideal code distance. The confinement row uses the actual support union $U$, bounded local degree, and the cutoff condition in Corollary 2; $C,\nu$ are independent of code size. Its enhanced fraction vanishes if $U(\log U)^{\nu}=o(N_{\rm chk})$. The numerator and denominator count the same measured $Z$ checks. Widths are rounded up and are sufficient, with no claim of optimality.

In toric codes, the protected plaquette ribbons relate the crossing parities of neighboring parallel representatives. An error silent on these ribbons must cross every such string with the same parity. A full strip in two dimensions contains a number of disjoint strings proportional to its width, whereas a full transverse tube in three dimensions contains a number proportional to its cross-sectional area. With the neighborhoods specified in Appendix, this gives

$$M(r)\geq r\quad(2D),\qquad M(r)\geq r^{2}\quad(3D).$$

Thus, for a fixed set of straight representatives with $U=O(d)$, widths $r=O(\log d)$ and $r=O(\sqrt{\log d})$ suffice in two and three dimensions, respectively. The three-dimensional gain comes from protecting the full tube; a single sheet would not enforce the same number of crossings.

For general CSS codes, linear confinement provides a different mechanism for suppressing silent crossings. Let $S_{X}=\operatorname{span}_{\mathbb{F}_{2}}\{a_{\mu}\}$ be the support space of the $X$ stabilizers. Linear confinement in the $X$-error sector means that

$$\displaystyle|x|_{\mathrm{red}} \displaystyle=\min_{s\in S_{X}}|x\oplus s|,$$

$$\displaystyle|\sigma(x)| \displaystyle\geq\kappa|x|_{\mathrm{red}}\quad\text{for }|x|_{\mathrm{red}}<T.$$

Here $|\sigma(x)|$ counts violated measured $Z$ checks, and $|x|_{\mathrm{red}}$ is the smallest error weight after multiplication by $X$ stabilizers. The constant $\kappa>0$ is independent of code size, and $T$ is the cutoff below which this linear syndrome growth holds. A family has *good linear confinement* if $T\geq c_{T}n^{\alpha}$ for constants $c_{T},\alpha>0$ independent of $n$ [41, 42]. Only the $X$-error sector is required here; Supplementary Note 3 states the definition and the reduction convention explicitly.

The linear bound is the robustness property established for quantum expander codes [43, 40]. Good linear confinement was subsequently shown to suffice for single-shot correction under local stochastic noise [41], extending earlier confinement arguments for subsystem codes [44]. It also enters the final decoding step of single-shot preparation via a dimension jump [42] and has been used to construct passive quantum memories at nonzero temperature [45]. Its classical analogue has been used to establish eigenstate localization in quantum-perturbed code Hamiltonians [46].

We enhance all checks touching the radius-$(r-1)$ neighborhood of the selected supports in $G_{Z}$. To remain silent, an error must cancel the syndrome produced in each layer by extending into the next. If a qubit meets at most $\Delta_{Z}$ measured checks, this requires

$$M(r)\geq\min\!\left\{T,(1+\kappa/\Delta_{Z})^{r}\right\}.$$

Our recovery bound needs only $T\geq c\log U$ with $c>1/|\log\lambda_{0}|$, a weaker requirement than good linear confinement because $U\leq n$. A width $O(\log\log U)$ then suffices. Bounded degree limits the corresponding enhanced set to $CU(\log U)^{\nu}$ checks, or the total check count if smaller, with $C,\nu$ depending only on the local degree and confinement constants. This also makes logarithmic strength in $U$ sufficient at fixed $k$. Combining these neighborhood counts with the finite-strength correction gives the resources in Table 1.

###### Corollary 2 (Geometric resources for local enhancement).

For a fixed nonempty logical register, uniform local constants, and $\lambda\leq\lambda_{0}<1$, the three constructions in Table 1 give $\|B\|_{1}\to 0$, $D_{\mathrm{AQEC}}\to 0$, and $F_{e}^{\star}\to 1$ at fixed finite bulk strength. The width coefficients are sufficiently large and $\delta>0$ is fixed. The confinement construction assumes $U\to\infty$ and $T\geq c\log U$, with $c>1/|\log\lambda_{0}|$.

Both toric constructions use $O(d\log d)$ enhanced checks. This is a vanishing fraction of the $\Theta(d^{2})$ checks in two dimensions and the $\Theta(d^{3})$ checks in three dimensions, as shown in Table 1. Their sufficient strength, $\beta_{R}=(\tfrac{1}{2}+\delta)\log d$, has the same logarithmic order as the necessary bounds from the preceding section. Those lower bounds apply to the common protected strength $\beta_{R}$ under independent flips at fixed $0<p<1$. Hence logarithmic strengthening is necessary and sufficient in order for these toric protocols; equality of the coefficients is not established.

For confinement, the smaller radius does not by itself imply a vanishing enhanced fraction. The enhanced fraction vanishes when $U(\log U)^{\nu}=o(N_{\rm chk})$, where $N_{\rm chk}$ counts all measured $Z$ checks. The resource estimate depends on the chosen representatives through their union $U$; it can be written in terms of distance $d$ when those representatives additionally satisfy $U=O(d)$. The neighborhood counts and strength estimates are derived in Appendix.

These resource savings concern a fixed number of selected logical qubits. Protecting the entire register of a constant-rate code is more demanding: a narrow neighborhood of each representative can collectively occupy an extensive part of the system. In fact, an extensive enhancement is necessary even to make the AQEC entropy per logical qubit vanish.

###### Corollary 3 (Enhancement cost for a growing logical register).

Suppose each qubit meets at most $\Delta_{Z}$ measured checks and all strengths outside an enhanced set are bounded by $\beta_{0}<\infty$, uniformly in size. Let $F_{\mathrm{hi}}$ be the set of physical qubits touched by the enhanced checks. For $k\geq 1$ selected logical qubits and independent flips at fixed $0<p<1$,

$$\frac{D_{\mathrm{AQEC}}}{k}\geq 2p(1-p)e^{-2\Delta_{Z}\beta_{0}}\left(1-\frac{|F_{\mathrm{hi}}|}{k}\right)_{+},$$

where $(z)_{+}=\max\{z,0\}$. Consequently, $D_{\mathrm{AQEC}}/k\to 0$ requires $|F_{\mathrm{hi}}|\geq[1-o(1)]k$. With uniformly bounded check weight and $k=\Theta(n)$, $\Omega(n)$ enhanced checks are necessary.

Local noise on the qubits outside $F_{\mathrm{hi}}$ still probes at least $(k-|F_{\mathrm{hi}}|)_{+}$ independent logical parities. Each retains a finite leakage contribution at bounded bulk strength, giving the lower bound above (Appendix). A small protection radius can thus coexist with an extensive total enhancement when many representatives are selected. Theorem 2 remains applicable to a growing register using its full support union $U$. Its implications for total AQEC entropy, entropy density, and full-register entanglement recovery are stated separately in Appendix.

### II.3 Wilson restoration and coherent logical operations

Local enhancement protects an encoded input against local noise in both two and three dimensions. Whether distant representatives act identically on that input remains a separate question. We therefore enhance two straight, parallel representatives $\ell_{1},\ell_{2}$ of the same logical class in a single preparation, while keeping the intervening bulk at fixed finite strength $\beta$. Their separation is at least $\alpha L$, with fixed $0<\alpha<1/2$. The state $|\psi_{\beta}\rangle$ includes both enhanced regions, as does the full strength profile abbreviated by its subscript.

Each representative defines an encoding isometry $V_{i}:\mathcal{H}_{L}\to\mathcal{H}_{Q}$ for one logical qubit. For $i=1,2$, its action in the logical basis of Eq. (3) is

$$\displaystyle V_{i}\bigl(a|0\rangle_{L}+b|1\rangle_{L}\bigr)$$

$$\displaystyle=a|\psi_{\beta}\rangle+bZ^{\ell_{i}}|\psi_{\beta}\rangle.$$

Thus $V_{i}$ maps an arbitrary logical input into the entire $n$-qubit physical system $Q$; the index $i$ specifies the representative used for the image of $|1\rangle_{L}$. Both encodings share the image of $|0\rangle_{L}$. Within each encoding, the two codewords are orthogonal because they have opposite eigenvalues of a complementary physical logical $X$ operator. In the projective code, $V_{1}=V_{2}$. At finite strength, their agreement is measured by the Wilson overlap

$$w=\langle W(C)\rangle_{\beta}=\langle\psi_{\beta}|Z^{\ell_{1}}Z^{\ell_{2}}|\psi_{\beta}\rangle,$$

where $C=\ell_{1}\oplus\ell_{2}$ and $0\leq w\leq 1$. In particular, $w\to 1$ makes the two physical encodings agree for every logical input (Appendix).

Figure 5: Wilson restoration and representative substitution. Two distant representatives are enhanced in the same preparation, with the bulk held at fixed finite strength. (a) In 2D, macroscopic unenhanced areas in both complementary fillings retain the suppression of the Wilson overlap, giving $w\to 0$. (b) In the strict 3D deconfined phase, a dual obstruction avoiding a full protected tube must extend over a distance of order its radius $r$. Subcritical dual-cluster tails and sufficiently strong checks give $w\to 1$ for the logarithmic radius in Eq. (32). The transverse inset shows a dual obstruction around one tube. (c) The circuit applies the distant representative to an arbitrary logical input $|\phi\rangle_{L}$ encoded by $V=V_{1}$. For control $|1\rangle_{c}$, replacing $\ell_{1}$ by $\ell_{2}$ produces code-space leakage $1-w^{2}$. The resulting limits differ despite the separate recoverability of both encodings under the stated low-noise conditions.

We now ask whether measurements confined near the two representatives can make $w$ approach one while the intervening bulk remains at finite strength. Recovery of the separate encodings is possible in either dimension; the bulk determines whether the same preparation also restores their agreement.

###### Theorem 3 (Wilson restoration and dimensional separation).

In two dimensions, suppose the enhanced strips have width $r=o(L)$ and both complementary fillings contain at least $cL^{2}$ unenhanced plaquettes. At fixed $0<\beta<\infty$, even projective enhancement satisfies

$$0\leq w\leq 2\exp[-c|\log\tanh\beta|L^{2}]\longrightarrow 0.$$

In three dimensions, fix the bulk in the strict deconfined phase of the uniform model [21, Theorem 5], equivalently

$$p^{*}(\beta)=\frac{2}{e^{2\beta}+1}<p_{c}^{\mathrm{FK}}(2;\mathbb{Z}^{3}),$$

where $p_{c}^{\mathrm{FK}}$ is the critical bond parameter of the Fortuin–Kasteleyn (FK) random-cluster model with cluster weight $q=2$ [47, 48]. Full enhanced tubes around both representatives give $w\to 1$ for

$$\displaystyle r \displaystyle=b\frac{\xi_{\beta}}{c_{g}}\log L,\qquad b>1,$$

$$\displaystyle\beta_{R} \displaystyle=(\tfrac{1}{2}+\delta)\log L,\qquad\delta>0.$$

Here $\xi_{\beta}<\infty$ is a decay length for subcritical dual clusters and $c_{g}>0$ depends on the tube geometry. Both are independent of $L$ at fixed bulk strength.

The two-dimensional obstruction comes from the unenhanced filling area [Fig. 5(a)]. Each unenhanced plaquette contributes a factor $\tanh\beta<1$, and a macroscopic number remains in each complementary filling. Sharpening checks near the boundary cannot remove this accumulated suppression.

In three dimensions, we adapt the random-cluster argument behind the perimeter law [21] to the locally enhanced preparation. The indicator coupling used in Refs. [21, 33] equals $2\beta_{p}$ in the action convention of Eq. (4). The plaquette random-cluster representation assigns the primal occupation parameter $\theta_{p}=1-e^{-2\beta_{p}}$ to a check of strength $\beta_{p}$. A dual edge is open when its primal plaquette is absent, and its FK bond parameter is

$$p_{e}^{*}=\frac{2(1-\theta_{p})}{\theta_{p}+2(1-\theta_{p})}=\frac{2}{e^{2\beta_{p}}+1}.$$

These are random-cluster parameters, distinct from the physical noise probability $p$. Stronger checks therefore reduce the dual bond parameters. A dual obstruction avoiding a protected tube must extend over a distance of order $r$, or wind around the torus [Fig. 5(b)]. At a fixed bulk point satisfying Eq. (31), the subcritical FK theorem of Ref. [49] supplies exponential cluster tails. Combining these tails with the tube geometry and the finite-torus duality gives Theorem 3; the finite-strength and topological corrections are derived in Appendix and Supplementary Note 4. Local enhancement thus restores $w\to 1$, beyond the decay reduction implied by a bulk perimeter law.

The same preparation also restores AQEC for each encoding when the full tubes contain the ribbons used in Sec. II.2 and the noise obeys $\lambda\leq\lambda_{0}<1$. With $d=L$, the enhanced checks number $O(L\log^{2}L)$, a fraction $O(\log^{2}d/d^{2})$ of all measured checks. The radius $O(\log d)$ here exceeds the sufficient $O(\sqrt{\log d})$ radius for AQEC alone in Table 1; these are two sufficient constructions, and do not establish a necessary extra cost for Wilson restoration. In two dimensions, the encodings can likewise be separately recoverable while their Wilson overlap vanishes.

This distinction has a direct consequence for logical operations on an already encoded state. Fix the target encoding $V=V_{1}$. With the basis convention of Eq. (3), the physical string $Z^{\ell_{1}}$ flips the logical labels, so $Z^{\ell_{1}}V=VX_{L}$, where $X_{L}=|0\rangle_{L}\langle 1|_{L}+|1\rangle_{L}\langle 0|_{L}$. For an ideal control qubit $c$, define

$$\displaystyle G_{j}={} \displaystyle|0\rangle_{c}\langle 0|_{c}\otimes I_{Q}$$

$$\displaystyle+|1\rangle_{c}\langle 1|_{c}\otimes Z^{\ell_{j}},\qquad j=1,2.$$

Here $I_{Q}$ is the identity on the physical target. Changing the representative replaces $G_{1}$ by $G_{2}$ while leaving the encoded input fixed. The relevant error is therefore the difference between these two actions on the same code space. The following identity relates that error directly to the Wilson overlap.

###### Corollary 4 (Replacing a representative in an encoded CNOT).

With $V=V_{1}$ and $I_{c}$ the identity on the control,

$$\displaystyle G_{1}(I_{c}\otimes V) \displaystyle=(I_{c}\otimes V)\operatorname{CNOT}_{c\to L},$$

$$\displaystyle\left\|(G_{2}-G_{1})(I_{c}\otimes V)\right\|_{\infty} \displaystyle=\sqrt{2(1-w)},$$

where $\operatorname{CNOT}_{c\to L}$ acts on the control and logical input, and $\|\cdot\|_{\infty}$ denotes the operator norm. For control $|1\rangle_{c}$, the second representative takes the target outside the fixed code space with probability $1-w^{2}$, for every logical target input.

In the enhanced three-dimensional preparation, either controlled string asymptotically implements the same logical CNOT on the fixed target encoding. In the two-dimensional setting of Theorem 3, the same substitution causes leakage approaching one for control $|1\rangle_{c}$, even when the target encoding is recoverable from the stated stochastic noise. The comparison concerns ideal controlled strings on a fixed encoding; implementing them with noisy local gates requires a separate circuit analysis. The overlap also determines the optimal common recovery when the representative used for encoding is undisclosed, as derived in Appendix.

## III Discussion

Finite-strength preparation is often judged by how much topological or long-range structure survives away from the projective limit. Our results show that this is not enough to determine whether the prepared state functions as a quantum code. What matters for recovery is how much information about the logical input remains accessible to local errors and, ultimately, to the noise environment. This changes the preparation problem from one of making the entire state uniformly close to an ideal code state to one of controlling the parts of the encoding map that expose logical information. For a fixed logical register, that control can be highly nonuniform: strengthening measurements only near selected logical supports is sufficient for recovery while the rest of the system stays at finite strength. In this sense, the relevant preparation resource is not simply global measurement fidelity, but where accuracy is placed relative to the logical information being protected.

The logarithmic strength scale gives this point a more general meaning. A local diagnostic can become small while a growing logical support still contains enough weakly distinguishable locations to reveal a finite amount of information collectively. Local indistinguishability at any one site is therefore not, by itself, a reliable proxy for recoverability in a growing code. The same mechanism survives beyond toric geometry whenever bounded check incidence allows local errors to probe selected logical parities. This suggests a useful way to think about imperfect code preparation: scalability is controlled not only by how strongly an individual check is measured, but also by how many locations carry the same logical information. The balance between these two quantities is what produces the logarithmic preparation scale in the toric protocols.

A second lesson is that finite-strength preparation separates two properties that coincide in an ideal stabilizer code. Recovering an unknown input does not automatically restore the equivalence of different physical representatives of a logical operator. Once the local leakage has been suppressed, the bulk can still matter for whether two representatives act coherently as the same logical operation on a fixed encoding. The Wilson overlap makes this statement operational: it is not merely a diagnostic of the prepared many-body state, but directly quantifies the error made when one physical representative is substituted for another. The contrast between two and three dimensions is therefore not simply another manifestation of area-law versus perimeter-law behavior. It shows that the bulk phase can become relevant to logical operation only after the more local requirement of recoverability has been satisfied. In the three-dimensional deconfined regime, suitable local enhancement can restore both properties; in two dimensions, recoverability can be restored while representative equivalence remains lost in the setting considered here.

These distinctions open several directions in which the present framework could become more general and more directly connected to fault-tolerant architectures. The first is to move beyond the fixed all-plus branch and ask how outcome-dependent preparation records should be incorporated into recovery and logical-operator equivalence. Doing so would turn the present conditioned analysis into a theory of imperfect measurement preparation with explicit record disorder and would clarify which information must be retained by a decoder. A second direction is to identify the analogue of Wilson restoration in general CSS and qLDPC codes, where two logical representatives are related by products of checks but no Euclidean filling surface is available. There, confinement, expansion, or other code-geometric properties may determine whether coherent representative equivalence can be restored together with recovery. Finally, incorporating efficient decoding and noisy implementations of logical operations would connect these static encoding criteria to circuit-level fault tolerance. That step is important because it would determine whether the separation found here between information recovery and logical-operator equivalence remains visible once preparation, decoding, and logical control are treated as one complete protocol.

## IV Appendix

### IV.1 Finite-strength preparation and error overlaps

The overlap of a codeword with a physical error depends on the checks reversed by that error. This dependence can be evaluated without assuming that the measured checks are independent. The ancilla circuit in Fig. 2(a) gives the normalized Kraus operator $M_{j,+}=e^{\beta_{j}B_{j}/2}/\sqrt{2\cosh\beta_{j}}$, with $\tanh(\beta_{j}/2)=\tan t_{j}$, up to a global phase in the selected branch [9, 10]. Supplementary Note 1 derives the ancilla contraction and its normalization.

Write $F_{\beta}=\exp[\frac{1}{2}\sum_{j}\beta_{j}B_{j}]$ and let $V_{0}|q\rangle_{L}=Z^{\ell(q)}|+\rangle^{\otimes n}$ be the zero-strength encoding. Complementary logical $X$ operators commute with $F_{\beta}$ and have eigenvalues $(-1)^{q_{a}}$ on its logical columns, making distinct columns orthogonal. Their norms are equal because $Z^{\ell(q)}$ is unitary and commutes with the filter. Consequently,

$$V_{0}^{\dagger}F_{\beta}^{2}V_{0}=Z_{\beta}I_{K},\qquad V_{\beta}=Z_{\beta}^{-1/2}F_{\beta}V_{0}.$$

The all-plus success probability $Z_{\beta}/\prod_{j}(2\cosh\beta_{j})$ is independent of the logical input, including inputs entangled with a reference. Normalizing the selected branch therefore yields a linear encoding isometry.

Every physical $X_{x}$ commutes with the complementary logical $X$ operators, so its matrix elements between distinct logical labels vanish. Commuting it through $Z^{\ell(q)}$ gives

$$\displaystyle\langle q_{\beta}|X_{x}|q^{\prime}_{\beta}\rangle \displaystyle=\delta_{qq^{\prime}}\chi_{q}(x)\kappa_{\beta}(x),$$

$$\displaystyle\kappa_{\beta}(x) \displaystyle=\langle\psi_{\beta}|X_{x}|\psi_{\beta}\rangle.$$

The logical dependence is entirely in the sign $\chi_{q}(x)$; the magnitude follows from the preparation filter. Moving $X_{x}$ between its two factors cancels precisely the checks in $\sigma(x)$. With $|+\rangle$ abbreviating $|+\rangle^{\otimes n}$,

$$\kappa_{\beta}(x)=\frac{\langle+|e^{\sum_{j\notin\sigma(x)}\beta_{j}B_{j}}|+\rangle}{\langle+|e^{\sum_{j}\beta_{j}B_{j}}|+\rangle}.$$

To bound this ratio, we use the high-temperature expansion of generalized Ising models [18, 37], $e^{\beta_{j}B_{j}}=\cosh\beta_{j}(1+\tanh\beta_{j}B_{j})$. Only products whose binary check supports sum to zero survive the expectation. After extracting the hyperbolic-cosine factors, the numerator retains a subset of the denominator’s nonnegative terms. This gives the upper bound below, including all check redundancies. For the lower bound, simultaneous diagonalization bounds the denominator of Eq. (38) by its numerator times $e^{\sum_{j\in\sigma(x)}\beta_{j}}$:

$$e^{-\sum_{j\in\sigma(x)}\beta_{j}}\leq\kappa_{\beta}(x)\leq\prod_{j\in\sigma(x)}\operatorname{sech}\beta_{j}.$$

The lower bound leaves a nonzero overlap whenever an error reverses finitely many checks of bounded strength. The upper bound quantifies its suppression when those checks are strengthened. On the square torus, the only check redundancies are the empty and full plaquette sets. Deleting the two checks incident on one edge gives the exact expression in Eq. (17). On the cubic torus, four checks meet each edge, giving the stated three-dimensional bounds. Supplementary Note 2 gives the exact redundancy sum and the full overlap calculation.

### IV.2 Complementary channel and recovery

Recovery can be characterized by the logical information transferred to the noise environment [22, 23, 24]. The same overlaps determine its complementary output. For any error distribution $P(x)$ in Eq. (9), a Stinespring dilation [50, Sec. 2.2.2] acts as $|\phi\rangle_{Q}\mapsto\sum_{x}\sqrt{P(x)}X_{x}|\phi\rangle_{Q}|x\rangle_{E}$. Encode one half of $|\Phi_{K}\rangle=K^{-1/2}\sum_{q}|q\rangle_{R}|q\rangle_{L}$ and trace out the physical output. Equation (37) gives

$$\displaystyle\rho_{RE} \displaystyle=\frac{1}{K}\sum_{q}|q\rangle_{R}\langle q|_{R}\otimes\rho_{E}^{q},$$

$$\displaystyle(\rho_{E}^{q})_{xy} \displaystyle=\sqrt{P(x)P(y)}\,\chi_{q}(x\oplus y)\kappa_{\beta}(x\oplus y).$$

The diagonal $P(x)$ is input-independent; logical information resides in the error-label coherences. Although this state is classical on $q$, different conditional environment states suppress coherence between logical sectors. The recovery task still concerns a quantum input. The environment here belongs to the subsequent noise and is distinct from the fixed preparation record.

With rows $(q,x)$ and columns $(q^{\prime},y)$, the normalized AQEC matrices of Ref. [30], defined in Eq. (10), equal $\rho_{RE}^{T}$ and $(I_{R}/K\otimes\rho_{E})^{T}$, respectively. Full transposition preserves relative entropy and trace norm, hence

$$\displaystyle D_{\mathrm{AQEC}} \displaystyle=I(R:E),$$

$$\displaystyle\varepsilon \displaystyle=\tfrac{1}{2}\|B\|_{1}=\tfrac{1}{2}\left\|\rho_{RE}-\frac{I_{R}}{K}\otimes\rho_{E}\right\|_{1}.$$

We use $D(\rho\|\sigma)=\operatorname{Tr}[\rho(\log\rho-\log\sigma)]$ and natural logarithms. Recovery is possible as these correlations vanish. Writing $\mathcal{V}_{\beta}(\rho)=V_{\beta}\rho V_{\beta}^{\dagger}$, the optimal squared entanglement fidelity is [51]

$$F_{e}^{\star}=\max_{\mathcal{R}}\langle\Phi_{K}|(\mathrm{id}_{R}\otimes\mathcal{R}\mathcal{N}\mathcal{V}_{\beta})(|\Phi_{K}\rangle\langle\Phi_{K}|)|\Phi_{K}\rangle.$$

This criterion uses the maximally mixed input on the entire selected register. The recovery acts on all physical qubits and returns that register; no efficiency or worst-case channel guarantee is assumed.

Uhlmann’s theorem relates recovery to decoupling [52, 22, 24]:

$$\displaystyle F_{e}^{\star} \displaystyle=\max_{\xi_{E}}F\!\left(\rho_{RE},\frac{I_{R}}{K}\otimes\xi_{E}\right),$$

$$\displaystyle F(\rho,\sigma) \displaystyle=\|\sqrt{\rho}\sqrt{\sigma}\|_{1}^{2},$$

where $\xi_{E}$ is an environment density matrix. Choosing $\xi_{E}=\rho_{E}$ and using the fidelity–trace-distance inequalities [53] gives $F_{e}^{\star}\geq(1-\varepsilon)^{2}$. Conversely, recovery with infidelity $u$ implies $\varepsilon\leq 2\sqrt{u}$. Together with quantum Pinsker’s inequality [50, Theorem 5.38], these give

$$\frac{\varepsilon^{2}}{4}\leq 1-F_{e}^{\star}\leq 2\varepsilon,\qquad D_{\mathrm{AQEC}}\geq 2\varepsilon^{2}.$$

Supplementary Note 2 gives the full purification argument and the trace-distance estimates.

The conversion to total AQEC entropy also depends on the size of the logical register. Equation (40) makes $D_{\mathrm{AQEC}}$ a Holevo information, bounded by $\log K$ [38]. Since the reference is classical in the same basis for $\rho_{RE}$ and its product comparator, the classical–quantum conditional-entropy continuity bound gives [39, Lemma 2]

$$\displaystyle D_{\mathrm{AQEC}} \displaystyle\leq\varepsilon\log K+(1+\varepsilon)h_{2}\!\left(\frac{\varepsilon}{1+\varepsilon}\right),$$

$$\displaystyle h_{2}(t) \displaystyle=-t\log t-(1-t)\log(1-t).$$

At fixed $k$, vanishing $D_{\mathrm{AQEC}}$, vanishing $\varepsilon$, and $F_{e}^{\star}\to 1$ are equivalent. If $k\geq 1$ grows, $\varepsilon\to 0$ still guarantees recovery of the entire register and $D_{\mathrm{AQEC}}/k\to 0$, whereas $k\varepsilon\to 0$ is sufficient for the total AQEC entropy to vanish. These information-theoretic conversions hold for arbitrary $P(x)$; independent flips and local stochasticity enter only the respective leakage and enhancement bounds.

### IV.3 Local and collective leakage

The local obstruction in Theorem 1 follows directly from the error-overlap matrix. Choose a physical site $e$ with $g(e)\neq 0$. Matrix entries whose error labels differ by $e$ carry the logical sign $\chi_{q}(e)$ and the common overlap $\kappa_{\beta}(e)$. A signed permutation pairs $(q,x)$ with $(q,x\oplus e)$ and cancels this sign. Its operator norm is one, so trace-norm duality gives [50, Sec. 1.1.3]

$$\displaystyle\|B\|_{1} \displaystyle\geq\kappa_{\beta}(e)\sum_{x}\sqrt{P(x)P(x\oplus e)}$$

$$\displaystyle=2\sqrt{p(1-p)}\,\kappa_{\beta}(e)$$

for independent flips. The sum includes every exterior error configuration; their probabilities sum to one. Thus the bound does not require the other qubits to remain error free. The same quantum Pinsker bound then yields

$$D_{\mathrm{AQEC}}\geq\tfrac{1}{2}\|B\|_{1}^{2}\geq 2p(1-p)\kappa_{\beta}(e)^{2}.$$

If each site meets at most $\Delta_{Z}$ measured checks and their strengths are bounded by $\beta_{0}$, Eq. (39) gives $D_{\mathrm{AQEC}}\geq 2p(1-p)e^{-2\Delta_{Z}\beta_{0}}$. At fixed $0<p<1$, a single site therefore leaves a positive lower bound independent of code size. The corresponding norm bound and Eq. (44) also give the recovery obstruction in Corollary 1. Its entropy-density statement follows by choosing sites that probe independent logical parities and applying the information chain rule, as proved in Supplementary Note 2.

Subsystem variance [26] identifies the local information responsible for this obstruction. The expectation of $X_{e}$ in a logical basis state is $\chi_{q}(e)\kappa_{\beta}(e)$, whereas its expectation in the maximally mixed code state is zero. Since $\|X_{e}\|_{\infty}=1$, the definition in Eq. (12) gives $\varepsilon_{\mathrm{SV}}(\{e\})\geq\kappa_{\beta}(e)$. In the toric codes, exact star constraints make the $Y_{e}$ and $Z_{e}$ expectations vanish for every encoded input. The entire single-edge marginal is therefore

$$\rho_{e}=\frac{1}{2}\left[I+\kappa_{\beta}(e)\sum_{q}(\rho_{L})_{qq}\chi_{q}(e)X_{e}\right].$$

The code-average marginal is $I/2$. The coefficient of $X_{e}$ ranges between $-\kappa_{\beta}(e)$ and $\kappa_{\beta}(e)$, with both endpoints attained by logical basis states, so the full trace norm gives $\varepsilon_{\mathrm{SV}}(\{e\})=\kappa_{\beta}(e)$. This maximization includes arbitrary logical superpositions. The same residual overlap thus quantifies local distinguishability before noise and bounds information lost to the noise environment. For a general CSS encoding the variance need not equal the overlap, so the noise bound remains stated in terms of $\kappa_{\beta}(e)$.

The replica construction for imperfectly prepared toric codes [30, Sec. V and Appendix C] extends to the selected CSS register and nonuniform strengths. The resulting traces show how local contributions enter along the selected representatives. For integer $m\geq 2$, multiplying the AQEC matrix around a replica cycle, with $x^{(m+1)}=x^{(1)}$, gives

$$\displaystyle K^{m-1}\operatorname{Tr}(\Lambda+B)^{m}$$

$$\displaystyle=\sum_{x^{(1)},\ldots,x^{(m)}}\prod_{\alpha=1}^{m}P(x^{(\alpha)})\kappa_{\beta}(x^{(\alpha)}\oplus x^{(\alpha+1)}).$$

Each error probability appears in two neighboring square roots, and the logical signs cancel around the closed cycle. The expression for $K^{m-1}\operatorname{Tr}\Lambda^{m}$ has the same weights, with the additional constraint $g(x^{(\alpha)}\oplus x^{(\alpha+1)})=0$ at every step. Inserting the filter ratio in Eq. (38) gives the classical replica partition functions derived in Supplementary Note 2. The constraint excludes precisely the error differences that distinguish selected logical inputs.

Consider the first local-error configurations in this sum: one replica contains a single error $e$, and all other replicas contain no error. The two adjacent differences are both $e$, giving a factor $\kappa_{\beta}(e)^{2}$. This contribution occurs in the full trace but is excluded from the comparator whenever $g(e)\neq 0$. Such a configuration can be placed in any replica and at any site on the union of selected representatives. A straight toric representative supplies $d$ such positions. The bounds on the local overlap involve only the two incident checks in 2D or four in 3D; at fixed finite strength, the overlap remains bounded below independently of the representative length. This counting is the origin of the accumulated leakage in the replica expansion.

At finite size, the AQEC entropy is recovered from these traces through

$$D_{\mathrm{AQEC}}=\left.\partial_{m}\log\frac{\operatorname{Tr}(\Lambda+B)^{m}}{\operatorname{Tr}\Lambda^{m}}\right|_{m=1}.$$

The matrix powers near one are defined spectrally. The derivative equals the relative entropy because $\operatorname{Tr}(B\log\Lambda)=0$, a consequence of $\operatorname{Tr}_{R}B=0$. Supplementary Note 2 evaluates the local replica coefficient while retaining the terms needed in this limit. A truncation at fixed integer $m$ cannot be continued to $m=1$ by discarding those terms, nor does a finite-size dilute expansion by itself give a bound uniform in $d$.

The fixed-noise statement in Theorem 1 follows from the collective estimate in the same Supplementary Note. For the $M$ sites specified there, the summed local signal is controlled by $\sum_{i}\kappa_{\beta}(e_{i})$, while its second moment involves $\sum_{i\neq j}\kappa_{\beta}(e_{i}\oplus e_{j})$. Disjoint syndrome supports bound the latter through Eq. (39), without assuming independent environment states. Data processing and Pinsker’s inequality [50, Ch. 5], together with a Cauchy–Schwarz estimate, give Eq. (16), whose denominator accounts for repeated signals about the same logical parity. With $M=d$, this proves Eq. (19) at fixed nonzero $p$. The same argument uses only the checks incident on those sites, so it also applies to their actual common enhanced strength $\beta_{R}$ when the bulk remains fixed.

### IV.4 Connected-component recovery bound

The finite-strength bound in Theorem 2 separates leakage from silent crossings from the error incurred by replacing the prepared state with its projection onto the enhanced-check sector. Write $|\psi_{\mathrm{soft}}\rangle=|\psi_{\boldsymbol{\beta}}\rangle$ for the finite-strength preparation. To bound the first contribution, consider

$$\Pi_{r}=\prod_{j\in\mathcal{P}_{r}}\frac{I+B_{j}}{2},\qquad|\psi_{r}\rangle=\frac{\Pi_{r}|\psi_{\mathrm{soft}}\rangle}{\sqrt{\langle\psi_{\mathrm{soft}}|\Pi_{r}|\psi_{\mathrm{soft}}\rangle}}.$$

This comparison state has the same exterior strengths and selected representatives as the finite-strength preparation. The projection is used only in the proof. Writing $\kappa_{r}(x)=\langle\psi_{r}|X_{x}|\psi_{r}\rangle$, the identity $\Pi_{r}X_{x}\Pi_{r}=0$ makes this overlap vanish whenever $\sigma(x)\cap\mathcal{P}_{r}\neq\varnothing$.

Decompose the error difference $x=u\oplus v$ into connected components in $G_{Z}$. Distinct components touch disjoint sets of measured checks, so their syndromes cannot cancel. A nonzero contribution that distinguishes logical labels $q,q^{\prime}$ must therefore contain silent components with different characters $\chi_{q},\chi_{q^{\prime}}$. Denote their class by $\mathcal{C}_{r}(q,q^{\prime})$. Character multiplication gives an exact expansion of the conditional environment-state difference into families of these components:

$$D^{q,q^{\prime}}:=\rho_{E}^{q}-\rho_{E}^{q^{\prime}}=\sum_{\begin{subarray}{c}\varnothing\neq\mathcal{F}\subseteq\mathcal{C}_{r}(q,q^{\prime})\\ \mathcal{F}\ \mathrm{compatible}\end{subarray}}D_{\mathcal{F}}^{q,q^{\prime}}.$$

Compatible families are mutually disconnected supports that can occur as complete components of one error difference. Each distinguishing component has character ratio $-1=1-2$, so expanding the product gives the signed coefficient $(-2)^{|\mathcal{F}|}$ in $D_{\mathcal{F}}^{q,q^{\prime}}$. Supplementary Note 3 gives the full matrix elements.

For a fixed family with union $S$, the two error labels must be complementary on $S$ and equal on its external vertex boundary. After fixing these assignments, the remaining matrix is, up to signs and the family coefficient, a cross-Gram matrix of the vectors $\sqrt{P(u)}X_{u}|\psi_{r}\rangle$. The Schatten inequality $\|A^{\dagger}C\|_{1}\leq\|A\|_{2}\|C\|_{2}$ [50, Sec. 1.1.3] bounds its trace norm by the square root of the corresponding row and column probabilities. These probabilities already sum over exterior errors. Summing the common boundary assignments by Cauchy–Schwarz, then applying local stochasticity to the complementary occupations of $S$, gives a factor $\eta^{|S|/2}$. The $2^{|S|}$ assignments and $2^{|\mathcal{F}|}\leq 2^{|S|}$ family coefficient consequently yield

$$\|D_{\mathcal{F}}^{q,q^{\prime}}\|_{1}\leq(4\sqrt{\eta})^{|S|}=\prod_{\Gamma\in\mathcal{F}}(4\sqrt{\eta})^{|\Gamma|}.$$

This estimate retains arbitrary noise correlations allowed by Eq. (21); it is a bound on the full operator, rather than on individual matrix elements.

Compatibility can now be dropped when summing these nonnegative norm bounds. Every distinguishing component intersects the selected support union, with $U$ possible anchors, and has size at least $M(r)$. The exponential bound on the number of connected supports in a graph of bounded degree [40] therefore gives

$$\sum_{\Gamma\in\mathcal{C}_{r}(q,q^{\prime})}(4\sqrt{\eta})^{|\Gamma|}\leq\frac{CU\lambda^{M(r)}}{1-\lambda},\qquad\lambda=4\mu\sqrt{\eta}<1.$$

The family sum is bounded by the exponential of this single-component sum minus one. Averaging over logical labels then gives

$$\displaystyle\|B_{\mathrm{hard}}\|_{1} \displaystyle\leq K^{-2}\sum_{q,q^{\prime}}\|D^{q,q^{\prime}}\|_{1}$$

$$\displaystyle\leq\exp\!\left[\frac{CU\lambda^{M(r)}}{1-\lambda}\right]-1.$$

The average introduces no factor growing with the logical dimension $K$. This proves the projective part of Theorem 2.

### IV.5 Finite-strength enhancement and resources

For the unsigned CSS checks and nonnegative preparation strengths considered here, the probability of violating a measured check is at most $e^{-2\beta_{j}}$. To obtain this inequality, remove that check’s coupling: the expansion in products of checks has nonnegative weights, hence a nonnegative expectation of $B_{j}$. Restoring its coupling reweights the two check eigenvalues by $e^{\pm\beta_{j}}$. A union bound therefore gives

$$\displaystyle\Pr(B_{j}=-1) \displaystyle\leq e^{-2\beta_{j}},$$

$$\displaystyle q_{r}:=1-\langle\Pi_{r}\rangle_{\mathrm{soft}} \displaystyle\leq|\mathcal{P}_{r}|e^{-2\beta_{R}}.$$

No independence of check violations is required. Within the protected sector, each enhanced filter acts as a scalar, so the normalized projection is precisely the hard state with the exterior strengths unchanged.

The preparation states have overlap $\sqrt{1-q_{r}}$. Their purifications with the same maximally entangled logical input have this overlap as well, because the selected representatives are unchanged and commute with $\Pi_{r}$. The pure-state trace-distance formula [53] gives distance $\sqrt{q_{r}}$ between these purifications. A common noise dilation and partial trace cannot increase this distance [50, Sec. 3.3], so the reference–environment states and their environment marginals obey the same bound. Thus

$$\varepsilon_{\mathrm{soft}}\leq\varepsilon_{\mathrm{hard}}+2\sqrt{q_{r}},$$

and $\|B\|_{1}=2\varepsilon$ gives

$$\|B_{\mathrm{soft}}\|_{1}\leq\|B_{\mathrm{hard}}\|_{1}+4\sqrt{|\mathcal{P}_{r}|}\,e^{-\beta_{R}}.$$

Together with Eq. (55), this proves the finite-strength bound in Theorem 2. The correction vanishes when $\sqrt{|\mathcal{P}_{r}|}e^{-\beta_{R}}\to 0$, including the case of an empty protected set.

A complementary proof keeps finite measurement strength throughout the component expansion. For a fixed family, extracting the overlap factors associated with its syndrome leaves a positive Gram kernel, as shown in Supplementary Note 3. The cross-Gram argument then gives

$$\|D_{\beta,\mathcal{F}}^{q,q^{\prime}}\|_{1}\leq\prod_{\Gamma\in\mathcal{F}}(4\sqrt{\eta})^{|\Gamma|}(\operatorname{sech}\beta_{R})^{|\sigma(\Gamma)\cap\mathcal{P}_{r}|}.$$

Here $D_{\beta,\mathcal{F}}^{q,q^{\prime}}$ is the same family contribution evaluated in the finite-strength state. Every component smaller than $M(r)$ has a protected syndrome; the remaining components are bounded by size. Summing gives

$$\|B_{\mathrm{soft}}\|_{1}\leq\exp\!\left[\frac{CU}{1-\lambda}\bigl(\lambda\operatorname{sech}\beta_{R}+\lambda^{M(r)}\bigr)\right]-1.$$

The two terms describe suppression by measurement strength and by crossing size. Its simple sufficient strength condition is $U\operatorname{sech}\beta_{R}\to 0$. The coefficients in Table 1 follow from the sharper soft–hard comparison, Eq. (58).

#### Protection geometry.

For toric codes, take an integer $r\geq 1$, set $r_{0}=\lfloor r/2\rfloor$, and assume $2r_{0}+1\leq L$. Include parallel translates of each selected straight string with transverse coordinates between $-r_{0}$ and $r_{0}$, and protect the plaquette ribbons joining neighboring translates. Silence on a ribbon $A_{y}$ implies

$$|\Gamma\cap\ell_{y}|+|\Gamma\cap\ell_{y+1}|=|\sigma(\Gamma)\cap A_{y}|=0\pmod{2}.$$

Odd crossing of the selected string propagates to every translate. The $2r_{0}+1$ strings in a two-dimensional strip are disjoint, giving $|\Gamma|\geq r$. A full three-dimensional tube contains $(2r_{0}+1)^{2}$ such strings, giving $|\Gamma|\geq r^{2}$. This proves Eq. (24).

For a family with linear confinement in the sense of Eq. (25) [41, 42], protect every check touching the radius-$(r-1)$ neighborhood of the selected union. Consider an error with no protected syndrome and nonzero selected logical parity. If its weight is at least $T$, it already satisfies Eq. (26). For a lighter error, first minimize its full support modulo $X$ stabilizers, preserving syndrome and logical parity, and then choose a distinguishing component $\Gamma$. Every subset of a minimum-weight support is itself reduced, since a stabilizer reducing that subset would also reduce the full support. Let $\Gamma_{t}$ be its intersection with the radius-$t$ neighborhood of the selected union. These supports have weight below $T$, so Eq. (25) gives $|\sigma(\Gamma_{t})|\geq\kappa|\Gamma_{t}|$. For $0\leq t<r$, each such check is protected. Silence of the full component forces it to meet the next layer, where each added qubit can cancel at most $\Delta_{Z}$ checks. Hence

$$|\Gamma_{t+1}|\geq(1+\kappa/\Delta_{Z})|\Gamma_{t}|.$$

Nonzero logical parity gives $|\Gamma_{0}|\geq 1$, and iteration proves Eq. (26), with growth capped at $T$. Supplementary Note 3 gives both geometric proofs.

#### Resources at fixed logical-register size.

For fixed straight toric registers, $U=O(d)$. Choose a fixed envelope $0<\lambda_{0}<1$ with $\lambda\leq\lambda_{0}$. Taking $r\geq(1+\delta)\log d/|\log\lambda_{0}|$ in two dimensions, or $r^{2}$ at least that large in three, gives $\lambda^{M(r)}\leq d^{-1-\delta}$ and hard leakage $O(d^{-\delta})$. Strips contain $O(dr)$ checks and full tubes $O(dr^{2})$, so both constructions use $O(d\log d)$ enhanced checks. With $\beta_{R}=(\tfrac{1}{2}+\delta)\log d$, Eq. (58) adds $O(d^{-\delta}\sqrt{\log d})$. Dividing by the total measured-check count, $\Theta(d^{2})$ or $\Theta(d^{3})$, gives the first two enhanced fractions in Table 1. These choices work for every fixed finite bulk strength; widths are rounded up.

For confinement, write $\gamma=1+\kappa/\Delta_{Z}>1$. Assume $U\to\infty$, choose $c>1/|\log\lambda_{0}|$, and require $T\geq c\log U$. This cutoff follows from good linear confinement as defined in Results, since $U\leq n$ and a uniform polynomial cutoff eventually exceeds $c\log U$ [41, 42]. The radius

$$r=\left\lceil\frac{\log(c\log U)}{\log\gamma}\right\rceil$$

then gives $M(r)\geq c\log U$ and $U\lambda^{M(r)}\to 0$. If $D_{G}\geq 2$ bounds the degree of $G_{Z}$, the neighborhood contains at most $CU(D_{G}+1)^{r}$ qubits. Bounded check incidence therefore gives

$$\displaystyle|\mathcal{P}_{r}| \displaystyle\leq\min\{N_{\rm chk},CU(\log U)^{\nu}\},$$

$$\displaystyle\nu \displaystyle=\frac{\log(D_{G}+1)}{\log\gamma}.$$

At $\beta_{R}=(\tfrac{1}{2}+\delta)\log U$, the finite-strength correction is $O(U^{-\delta}(\log U)^{\nu/2})\to 0$. This proves the confinement row of Table 1 and completes Corollary 2. The enhanced fraction vanishes under the additional condition $U(\log U)^{\nu}=o(N_{\rm chk})$; a small radius alone does not ensure a small fraction.

For the toric protocols, logarithmic strength is also necessary under independent flips at fixed $0<p<1$: all checks incident on the selected straight string lie in its protected neighborhood, so the collective bound of Theorem 1 applies to their common actual strength $\beta_{R}$. This necessity statement uses the independent-noise model, whereas the sufficient construction allows uniformly weak local-stochastic noise. It concerns the actual strength used in the protocol; a lower bound $\beta_{j}\geq\beta_{R}$ alone cannot establish necessity for its parameter $\beta_{R}$.

#### Recovery and entropy for a growing logical register.

The cost of protecting many logical qubits is constrained by the physical sites left outside the enhanced checks. The binary matrix with rows $\ell_{1},\ldots,\ell_{k}$ has rank $k$. Deleting columns in $F_{\mathrm{hi}}$, the qubits touched by the enhanced checks, leaves rank at least $(k-|F_{\mathrm{hi}}|)_{+}$. Choose sites $e_{a}$ with independent remaining columns $g(e_{a})$. For a uniformly mixed logical register, the bits $g(e_{a})\cdot q$ are independent and uniform. Let $E_{e_{a}}$ be the environment qubit recording the absence or presence of a physical flip at $e_{a}$. Under independent flips at fixed $0<p<1$, the information chain rule and data processing [50, Ch. 5], together with the single-site environment bound in Supplementary Note 2, give

$$\displaystyle D_{\mathrm{AQEC}} \displaystyle\geq\sum_{a}I(g(e_{a})\cdot q:E_{e_{a}})$$

$$\displaystyle\geq 2p(1-p)\sum_{a}\kappa_{\beta}(e_{a})^{2}.$$

If all exterior strengths are at most $\beta_{0}$ and each qubit touches at most $\Delta_{Z}$ measured checks, then $\kappa_{\beta}(e_{a})\geq e^{-\Delta_{Z}\beta_{0}}$. Substitution proves the footprint bound in Corollary 3. Vanishing entropy density consequently requires $|F_{\mathrm{hi}}|\geq[1-o(1)]k$; bounded check weight makes an extensive number of enhanced checks necessary when $k=\Theta(n)$.

The upper bound in Theorem 2 also applies to a growing register, using its actual support union $U$ and uniform local constants. If its right-hand side tends to zero, Eqs. (44) and (45) give full-register entanglement recovery and $D_{\mathrm{AQEC}}/k\to 0$. To make the total entropy vanish, the continuity bound gives the stronger sufficient conditions

$$kU\lambda^{M(r)}\longrightarrow 0,\qquad k\sqrt{|\mathcal{P}_{r}|}\,e^{-\beta_{R}}\longrightarrow 0.$$

Without the factors $k$, these conditions already suffice for recovery and vanishing entropy density. The extra factors ensure vanishing total entropy and are not claimed necessary for recovery. Supplementary Note 3 gives the register-dependent estimates.

### IV.6 Wilson restoration on a finite torus

Theorem 3 compares two representatives enhanced in the same preparation. Their Wilson overlap depends on the checks between them as well as those near their supports. Because $W(C)$ is diagonal, this dependence can be evaluated in the Born measure of the prepared state. Write $Z_{e}=(-1)^{s_{e}}$ with $s_{e}\in\mathbb{F}_{2}$; the plaquette parity $(\delta s)_{p}$ is the sum of these bits around $p$. Squaring the preparation amplitudes gives

$$\pi_{\boldsymbol{\beta}}(s)=\frac{\exp[\sum_{p}\beta_{p}(-1)^{(\delta s)_{p}}]}{\sum_{s^{\prime}}\exp[\sum_{p}\beta_{p}(-1)^{(\delta s^{\prime})_{p}}]}.$$

Each unoriented plaquette is counted once, and all chains and intersections below have $\mathbb{F}_{2}$ coefficients.

In two dimensions, the high-temperature expansion [37, Sec. 7], $e^{\beta_{p}B_{p}}=\cosh\beta_{p}(1+u_{p}B_{p})$, and the sum over edge bits retain plaquette sets with boundary zero in the denominator and boundary $C$ in the numerator. The only fillings are the two complementary regions $S$ and $S^{c}$, giving

$$w=\frac{\prod_{p\in S}u_{p}+\prod_{p\in S^{c}}u_{p}}{1+\prod_{p}u_{p}},\qquad u_{p}=\tanh\beta_{p}.$$

The denominator is at least one, and every enhanced-plaquette factor is at most one. Hence $w$ is bounded by $(\tanh\beta)^{|S\setminus\mathcal{P}_{r}|}+(\tanh\beta)^{|S^{c}\setminus\mathcal{P}_{r}|}$. When each filling retains at least $cL^{2}$ unenhanced plaquettes, this proves the two-dimensional part of Theorem 3, including the limit of projective enhancement.

In three dimensions, we adapt the random-cluster and dual-linking arguments used by Duncan and Schweinhart to prove the perimeter law [21, Secs. 5, 7, and 9]. Our setting has nonuniform couplings and two winding representatives on a finite torus. The plaquette coupling of Ref. [21, Sec. 5.1] gives a direct representation in this setting: conditional on the open plaquette set $A$, the gauge configurations are uniform subject to $B_{p}=+1$ for $p\in A$. Their Wilson character averages to one when $C$ bounds a chain of open plaquettes and to zero otherwise. Thus $w$ is the filling probability. Supplementary Note 4 derives this identity for the present couplings and bounds the obstructions that remain after local enhancement.

The parameter conventions matter in applying this representation. The identity $e^{\beta_{p}B_{p}}=e^{-\beta_{p}}e^{2\beta_{p}\mathbf{1}_{\{B_{p}=+1\}}}$ shows that the indicator-action coupling of Refs. [21, 33] is $2\beta_{p}$. The primal plaquette parameter is $\theta_{p}=1-e^{-2\beta_{p}}$. A dual edge is open when its primal plaquette is absent, and its parameter is

$$p_{e}^{*}=\frac{2(1-\theta_{p})}{\theta_{p}+2(1-\theta_{p})}=\frac{2}{e^{2\beta_{p}}+1}.$$

These are random-cluster weight parameters with cluster weight $q=2$, distinct from the physical noise probability. Stronger checks decrease $p_{e}^{*}$.

On the dual torus, write $D$ for the set of open edges. The Fortuin–Kasteleyn (FK) random-cluster measure is a probability distribution on these configurations [47, 48], with weights

$$\phi_{L,\boldsymbol{p}^{*},2}(D)\propto 2^{c(D)}\prod_{e\in D}p_{e}^{*}\prod_{e\notin D}(1-p_{e}^{*}).$$

Here $c(D)$ counts connected components, including isolated vertices, on the graph with periodic boundaries; the weights are normalized over all $D$. Each component contributes a factor two, corresponding to its two spin assignments in the Ising representation. This cluster factor correlates the edge occupations, so $p_{e}^{*}$ is a weight parameter rather than the marginal probability that $e$ is open.

Plaquette-to-edge duality on a torus also retains winding information [33, Sec. 4.3]. Keeping the ordinary gauge weights, the rank calculation in Supplementary Note 4 gives the induced dual law for our inhomogeneous couplings:

$$\nu^{*}(D)=\frac{2^{-h(D)}\phi_{L,\boldsymbol{p}^{*},2}(D)}{\mathbb{E}_{\phi_{L,\boldsymbol{p}^{*},2}}[2^{-h(D)}]},$$

where $h(D)$ counts the independent winding classes carried by $D$, with coefficients in $\mathbb{F}_{2}$. The factor $2^{-h(D)}$ is the topological correction to the standard FK distribution. Since the torus has three independent periodic directions, $0\leq h(D)\leq 3$; both this factor and its FK average lie in $[1/8,1]$. Thus any event probability under $\nu^{*}$ is at most eight times its probability under periodic FK. This comparison allows the standard random-cluster estimates to be used for the gauge model.

At the fixed bulk point in Eq. (31), the dual FK model is subcritical. Theorem 1.2 of Ref. [49] gives exponential decay of connections from the center to the wired boundary of a finite graph-distance ball. This is also the probability estimate used in the perimeter-law proof [21, Theorem 36]. For unit bond couplings, Ref. [49] uses an inverse-temperature parameter $b_{\mathrm{FK}}$ with bond parameter $1-e^{-b_{\mathrm{FK}}}$, so our bulk parameter corresponds to

$$b_{\mathrm{FK}}=-\log[1-p^{*}(\beta)]=-\log\tanh\beta.$$

To use this theorem on the inhomogeneous torus, condition periodic FK on the edges outside a ball that lifts to $\mathbb{Z}^{3}$. Exterior connections identify some boundary vertices. The fully wired condition identifies all of them and therefore gives the largest connection probabilities. Together with monotonicity in the edge parameters [48, Chs. 3–4], the inequality $p_{e}^{*}\leq p^{*}(\beta)$ bounds the conditional connection probability by that of the homogeneous wired ball. Averaging over the exterior and including the factor-eight comparison yields

$$\nu^{*}\{v\leftrightarrow\partial B_{R}(v)\}\leq C_{\beta}e^{-R/\xi_{\beta}},\quad 1\leq R\leq L/4,$$

where $B_{R}(v)$ is the graph-distance ball about a dual vertex $v$. A union over vertices also bounds the probability of a cluster with periodic diameter at least $L/4$ by $C_{\beta}L^{3}e^{-c_{\beta}L}$. The constants are uniform in the enhanced parameters and system size at fixed bulk strength; no uniformity at the critical point is assumed.

Protect the plaquettes whose dual edges lie within cell-incidence distance $r$ of $C=\ell_{1}\oplus\ell_{2}$. For $1\leq r\leq c_{\alpha}L$, with $c_{\alpha}<\min\{\alpha/8,1/16\}$, these full tubes contain $|\mathcal{P}_{r}|=O(L(r+1)^{2})$ checks. Projective enhancement closes every dual edge in the tubes. If an open filling fails to exist, linear duality supplies an Eulerian dual chain with odd intersection with a filling $S$. Exclude the macroscopic-cluster event just bounded. Each remaining cluster lifts to a contractible box, and at least one Eulerian part $\gamma$ has odd intersection with $S$. It bounds a dual surface $A_{\gamma}$ inside that box, so

$$1=\gamma\cdot S=(\partial A_{\gamma})\cdot S=A_{\gamma}\cdot C.$$

The surface must meet $C$, and the cluster therefore approaches $C$ within a distance proportional to its diameter. A cluster avoiding the protected tube must consequently have diameter at least $c_{g}r$. At diameter scale $s$, it has an anchor among $O(L(s+1)^{2})$ edges near $C$. Applying Eq. (72) at these anchors and summing over dyadic scales bounds the remaining filling-failure probability by $C_{\beta}L(r+1)^{2}e^{-c_{g}r/\xi_{\beta}}$, after adjusting geometric constants.

For finite-strength enhancement, a protected edge has conditional open probability at most $p_{e}^{*}\leq 2e^{-2\beta_{R}}$ under ordinary FK. If $E_{r}$ is the event that any protected dual edge is open, the factor-eight comparison and a union bound give

$$\nu^{*}(E_{r})\leq 16|\mathcal{P}_{r}|e^{-2\beta_{R}}.$$

Conditioning all protected edges to be closed makes their local weight factors constant and reproduces the projectively enhanced dual law exactly, including its topological weight. The Wilson deficit is thus bounded by the projective deficit plus $\nu^{*}(E_{r})$:

$$\displaystyle 1-w\leq{} \displaystyle C_{\beta}L(r+1)^{2}e^{-c_{g}r/\xi_{\beta}}$$

$$\displaystyle+C_{\beta}L^{3}e^{-c_{\beta}L}+C_{\beta}Lr^{2}e^{-2\beta_{R}}.$$

The three terms respectively control local obstructing clusters, macroscopic clusters, and residual open edges in the protected tubes. For the choices in Eq. (32), with $r$ rounded upward, they are $O(L^{1-b}\log^{2}L)$, $O(L^{3}e^{-c_{\beta}L})$, and $O(L^{-2\delta}\log^{2}L)$. All vanish, while $r\leq c_{\alpha}L$ and $\beta_{R}\geq\beta$ hold for sufficiently large $L$.

The same preparation restores AQEC under the separate low-noise assumption $\lambda\leq\lambda_{0}<1$. The cell-incidence and qubit check-graph distances differ only by fixed factors, so the full tubes contain the AQEC ribbons at width proportional to $r$. Their minimum silent distinguishing size is then proportional to $r^{2}$, making the projective activity $O(Le^{-c(\log L)^{2}})$ for some $c>0$. The $O(L\log^{2}L)$ enhanced checks give a soft–hard AQEC correction $O(L^{-\delta}\log L)$. Both contributions vanish for either chosen encoding. Supplementary Notes 3 and 4 give the geometric comparison and the complete recovery and Wilson estimates.

### IV.7 Controlled strings and common recovery

The operation in Corollary 4 acts on the fixed target encoding $V=V_{1}$; only its physical representative is changed. The two encodings share their zero codeword, while their one codewords have overlap $w$. Opposite eigenvalues of the complementary physical logical $X$ symmetry make the cross-sector overlaps vanish. Thus, in the ordered logical basis $(|0\rangle_{L},|1\rangle_{L})$,

$$V_{1}^{\dagger}V_{2}=\diag(1,w),\qquad\|V_{1}-V_{2}\|_{\infty}=\sqrt{2(1-w)}.$$

The norm follows from $(V_{1}-V_{2})^{\dagger}(V_{1}-V_{2})=\diag(0,2(1-w))$. In particular, $w\to 1$ makes the encodings agree on arbitrary logical inputs, including inputs entangled with a reference.

For the fixed encoding, $Z^{\ell_{1}}V=VX_{L}$. Commutativity of the two physical strings and the same logical symmetry give

$$V^{\dagger}Z^{\ell_{2}}V=wX_{L},\qquad V^{\dagger}Z^{\ell_{1}}Z^{\ell_{2}}V=wI_{L}.$$

Consequently $[(Z^{\ell_{2}}-Z^{\ell_{1}})V]^{\dagger}[(Z^{\ell_{2}}-Z^{\ell_{1}})V]=2(1-w)I_{L}$. Since replacing $G_{1}$ by $G_{2}$ changes only the control-one block, its largest singular value gives Eq. (35). The projection onto the fixed code space is $VV^{\dagger}$, and

$$V^{\dagger}Z^{\ell_{2}}VV^{\dagger}Z^{\ell_{2}}V=w^{2}I_{L}.$$

For control $|1\rangle_{c}$, the target therefore remains in the code with probability $w^{2}$ for every logical input. This proves the leakage statement $1-w^{2}$. Tensoring the operator identities with a reference identity leaves these conclusions unchanged.

The overlap also constrains recovery when the encoder choice is undisclosed. With no subsequent noise, the optimal worst-choice fidelity of a single recovery $\mathcal{R}$ from the full physical system $Q$ to the logical qubit is

$$\max_{\mathcal{R}}\min_{i=1,2}F_{e}(\mathcal{R}\mathcal{V}_{i})=\frac{1+\sqrt{(1+w)/2}}{2},$$

where $\mathcal{V}_{i}(\rho_{L})=V_{i}\rho_{L}V_{i}^{\dagger}$ and $F_{e}$ is the squared entanglement fidelity for a maximally mixed logical qubit [51]. The equal mixture of encoders retains coherence $\sqrt{(1+w)/2}$ between their shared zero codeword and the normalized symmetric combination of their one codewords. Cauchy–Schwarz bounds the recovered coherence, and a recovery using the symmetric and antisymmetric combinations attains the displayed fidelity for both encoders (Supplementary Note 4). Subsequent common noise cannot improve this optimum, since its composition with a recovery is already among the channels optimized above. Conversely, $w\to 1$ transfers any successful fixed recovery under the same noise between the two encodings by channel contractivity [50, Sec. 3.3]. The common-recovery result relies on the shared zero codeword and concerns an unknown encoder choice; the controlled-string result keeps the encoding fixed throughout.

## Acknowledge

This work was supported by Quantum Science and Technology-National Science and Technology Major Project (Grant No. 2021ZD0302400), Shanghai Municipal Science and Technology (Grant No. 25LZ2600200), and National Natural Science Foundation of China (Grants No. 92365111).

Detailed Derivations and Proofs of the Theorems

## Supplementary Note 1: Finite-strength preparation and bare Wilson loops

The finite-strength measurement instrument fixes both the conditional encoding and the classical measure used to evaluate its Wilson observables. We derive this connection for general CSS codes before specializing to the square and cubic toric codes. The two-dimensional Wilson expression is exact at finite volume. In three dimensions, high- and low-temperature expansions establish the area and perimeter mechanisms, and a sharp-transition theorem extends the corresponding laws to the full strict phases. Wilson restoration by local enhancement is proved in Supplementary Note 4.

### 1.1 Ancilla circuit and measurement strength

Let $B_{j}$ be a Hermitian Pauli check, $B_{j}^{2}=I$, and let $a$ denote a fresh ancilla prepared in $|+\rangle_{a}=(|0\rangle_{a}+|1\rangle_{a})/\sqrt{2}$. The circuit in the main text is the standard Pauli finite-strength measurement construction [1, 2]:

$$U_{j}(t_{j})=e^{-it_{j}Z_{a}\otimes B_{j}}=\cos t_{j}\,I-i\sin t_{j}\,Z_{a}\otimes B_{j},\qquad 0\leq t_{j}\leq\pi/4.$$

The angle $t_{j}$ is the integrated coupling in units of $\hbar$; for an interaction Hamiltonian $H_{j}(\tau)=g_{j}(\tau)Z_{a}\otimes B_{j}$, $t_{j}=\hbar^{-1}\int g_{j}(\tau)\,d\tau$. It is not a duration by itself. The displayed multiqubit gate specifies the measurement instrument; no assumption of native multiqubit hardware is needed for the recovery results.

For an arbitrary data state $|\phi\rangle$, the joint state is

$$U_{j}(t_{j})|+\rangle_{a}|\phi\rangle=\frac{|0\rangle_{a}e^{-it_{j}B_{j}}|\phi\rangle+|1\rangle_{a}e^{it_{j}B_{j}}|\phi\rangle}{\sqrt{2}}.$$

Measure $Y_{a}$ and label its eigenstate $|y_{s}\rangle=(|0\rangle+is|1\rangle)/\sqrt{2}$, $s=\pm 1$. The unnormalized data branch follows by taking the ancilla inner product:

$$\displaystyle\langle y_{s}|U_{j}(t_{j})|+\rangle_{a} \displaystyle=\frac{e^{-it_{j}B_{j}}-ise^{it_{j}B_{j}}}{2}$$

$$\displaystyle=\frac{1-is}{2}(\cos t_{j}\,I+s\sin t_{j}\,B_{j})$$

$$\displaystyle=e^{-is\pi/4}\frac{\cos t_{j}\,I+s\sin t_{j}\,B_{j}}{\sqrt{2}}.$$

The phase $e^{-is\pi/4}$ is global within a fixed readout branch and has no physical effect. Thus $s$ in the positive filter below is precisely the $Y_{a}$ eigenvalue, with the same sign convention as the basic Pauli circuit in Ref. [2].

Define $\beta_{j}\geq 0$ by $\tanh(\beta_{j}/2)=\tan t_{j}$. Using $e^{s\beta_{j}B_{j}/2}=\cosh(\beta_{j}/2)I+s\sinh(\beta_{j}/2)B_{j}$ and $\cosh\beta_{j}=\cosh^{2}(\beta_{j}/2)+\sinh^{2}(\beta_{j}/2)$ yields

$$M_{j,s}=\frac{\cos t_{j}\,I+s\sin t_{j}\,B_{j}}{\sqrt{2}}=\frac{e^{s\beta_{j}B_{j}/2}}{\sqrt{2\cosh\beta_{j}}}.$$

The useful equivalent parameter conversions are

$$\boxed{\ \beta_{j}=2\operatorname{artanh}(\tan t_{j})=\log\tan(\pi/4+t_{j}),\quad\tanh\beta_{j}=\sin(2t_{j}),\quad\operatorname{sech}\beta_{j}=\cos(2t_{j}).\ }$$

These identities hold for $0\leq t_{j}<\pi/4$ and extend by a limit at $\pi/4$. In particular, the amplitude exponent is $\beta_{j}B_{j}/2$, whereas the squared-amplitude (classical gauge) exponent is $\beta_{j}B_{j}$. The expansion weights used below are denoted by $u_{j}=\tanh\beta_{j}$ to keep them distinct from the interaction angles $t_{j}$.

The POVM effects and probabilities for a normalized data density matrix $\rho$ are

$$\displaystyle M_{j,s}^{\dagger}M_{j,s} \displaystyle=\frac{I+s\tanh\beta_{j}B_{j}}{2},\qquad\sum_{s=\pm 1}M_{j,s}^{\dagger}M_{j,s}=I,$$

$$\displaystyle p_{j}(s\mid\rho) \displaystyle=\frac{1+s\tanh\beta_{j}\operatorname{Tr}(B_{j}\rho)}{2},\qquad\rho_{j,s}=\frac{M_{j,s}\rho M_{j,s}^{\dagger}}{p_{j}(s\mid\rho)}.$$

The conditional state is defined when its probability is nonzero. At $t_{j}=0$ both outcomes have probability $1/2$ and leave the state unchanged. At $t_{j}\uparrow\pi/4$, $M_{j,s}\to(I+sB_{j})/2$. For a $B_{j}$ eigenstate with eigenvalue $b=\pm 1$, an incorrect readout has probability $(1-\sin 2t_{j})/2$. For a superposition, however, the finite measurement also changes amplitudes coherently. It is not equivalent to a projective measurement followed only by a classical readout error  [3, 4, 5].

### 1.2 Postselection, normalization, and logical inputs

For the CSS preparation, the measured checks are unsigned $Z$ operators, $B_{j}=Z^{h_{j}}$, where the binary vectors $h_{j}$ are the rows of $H_{Z}\in\mathbb{F}_{2}^{m_{Z}\times n}$. They commute, and their rows need not be independent. For a complete record $\boldsymbol{s}=(s_{1},\ldots,s_{m_{Z}})$, discarding only the irrelevant global phase gives

$$K_{\boldsymbol{s}}=\prod_{j}M_{j,s_{j}}=\frac{F_{\beta,\boldsymbol{s}}}{\sqrt{\prod_{j}2\cosh\beta_{j}}},\qquad F_{\beta,\boldsymbol{s}}=\exp\!\left(\frac{1}{2}\sum_{j}s_{j}\beta_{j}B_{j}\right).$$

Hence $\Pr(\boldsymbol{s}\mid\rho)=\operatorname{Tr}(K_{\boldsymbol{s}}\rho K_{\boldsymbol{s}}^{\dagger})$ for an arbitrary input. For $|+\rangle^{\otimes n}$, define

$$Z_{\beta,\boldsymbol{s}}=\langle+|^{\otimes n}F_{\beta,\boldsymbol{s}}^{2}|+\rangle^{\otimes n},\qquad|\psi_{\beta,\boldsymbol{s}}\rangle=Z_{\beta,\boldsymbol{s}}^{-1/2}F_{\beta,\boldsymbol{s}}|+\rangle^{\otimes n}.$$

A fixed record therefore gives a pure state. Postselection in this paper means retaining precisely $s_{j}=+1$ for all $j$. Writing $F_{\beta}$ and $Z_{\beta}$ for this record,

$$K_{+}|+\rangle^{\otimes n}=\frac{F_{\beta}|+\rangle^{\otimes n}}{\sqrt{\prod_{j}2\cosh\beta_{j}}},\quad|\psi_{\beta}\rangle=\frac{F_{\beta}|+\rangle^{\otimes n}}{\sqrt{Z_{\beta}}},\quad p_{+}=\frac{Z_{\beta}}{\prod_{j}2\cosh\beta_{j}}.$$

No independence of the measured checks has been assumed. To make the postselection cost explicit even for redundant checks, expand $e^{\beta_{j}B_{j}}=\cosh\beta_{j}(I+\tanh\beta_{j}B_{j})$. A check product has a nonzero expectation in $|+\rangle^{\otimes n}$ exactly when its binary support vanishes. Consequently,

$$p_{+}=2^{-m_{Z}}\sum_{a\in\ker H_{Z}^{T}}\prod_{j:a_{j}=1}\tanh\beta_{j}.$$

Independent rows give $p_{+}=2^{-m_{Z}}$; in the fully projective limit, $p_{+}\to 2^{-\operatorname{rank}H_{Z}}$. Thus the selected branch need not have size-independent probability. Our enhanced-check counts quantify control within this conditioned protocol, not the expected number of preparation attempts. At finite strengths all records have nonzero probability; in the projective limit, inconsistent records imposed by check redundancies have zero probability.

Discarding the readout produces a different channel  [1, 2, 6]. For one check,

$$\sum_{s}M_{j,s}\rho M_{j,s}^{\dagger}=\cos^{2}t_{j}\,\rho+\sin^{2}t_{j}\,B_{j}\rho B_{j}.$$

For all checks the unconditioned output is $\sum_{\boldsymbol{s}}K_{\boldsymbol{s}}\rho K_{\boldsymbol{s}}^{\dagger}$; retaining a classical record instead gives $\sum_{\boldsymbol{s}}|\boldsymbol{s}\rangle\langle\boldsymbol{s}|\otimes K_{\boldsymbol{s}}\rho K_{\boldsymbol{s}}^{\dagger}$. Neither object is the all-plus pure branch. Other fixed records put signs $s_{j}\beta_{j}$ in the gauge action; the Born-weighted ensemble is the disordered problem studied in Ref. [2]. The present all-plus branch has a nonnegative, disorder-free gauge coupling.

The same conditioned operation encodes an unknown logical input. Choose $k$ ideal logical $Z$ representatives $\ell_{a}$ that are independent modulo $\operatorname{row}H_{Z}$, put $K=2^{k}$, and write $\ell(q)=\bigoplus_{a=1}^{k}q_{a}\ell_{a}$ for $q\in\mathbb{F}_{2}^{k}$. Here $\mathcal{H}_{L}$ is the $K$-dimensional logical input space and $\mathcal{H}_{Q}=(\mathbb{C}^{2})^{\otimes n}$ is the full physical space. The map $V_{0}:\mathcal{H}_{L}\to\mathcal{H}_{Q}$ defined by $V_{0}|q\rangle_{L}=Z^{\ell(q)}|+\rangle^{\otimes n}$ is an isometry; $V_{0}$ denotes the zero-strength encoding. Since $F_{\beta}^{2}$ expands entirely into $Z$ stabilizer products,

$${}_{L}\langle q|V_{0}^{\dagger}F_{\beta}^{2}V_{0}|q^{\prime}\rangle_{L}=\langle+|^{\otimes n}Z^{\ell(q\oplus q^{\prime})}F_{\beta}^{2}|+\rangle^{\otimes n}=Z_{\beta}\delta_{qq^{\prime}}.$$

For $q\neq q^{\prime}$, the selected logical class cannot be canceled by a check product; for $q=q^{\prime}$, commutation makes the norm independent of $q$. Therefore $K_{+}V_{0}=\sqrt{p_{+}}\,V_{\beta}$ with $V_{\beta}=Z_{\beta}^{-1/2}F_{\beta}V_{0}$ and $V_{\beta}^{\dagger}V_{\beta}=I_{K}$. Its physical codewords are $|q_{\beta}\rangle=V_{\beta}|q\rangle_{L}=Z^{\ell(q)}|\psi_{\beta}\rangle$. Tensoring this identity with $I_{R}$ shows that success is input independent even for a logical input entangled with a reference $R$. The normalized successful operation is a linear encoding isometry. The same argument applies to every nonzero-probability fixed record; only the all-plus branch is used below. Supplementary Lemma 2.1 relates this encoding to the $X$-error overlap kernel.

### 1.3 Why the $B_{j}$ sector is the relevant recovery problem

CSS codes separate the two Pauli syndrome sectors [7, 8]. Our preparation treats them asymmetrically. Every $X$ check $A_{\mu}$ stabilizes $|+\rangle^{\otimes n}$ and commutes with both $F_{\beta}$ and $Z^{\ell(q)}$, so

$$A_{\mu}V_{\beta}=V_{\beta}.$$

For toric codes this fixes every vertex charge, while the weakened plaquette constraints allow flux fluctuations [9, 10, 2]. Equation (S14) detects a $Z$ operator with nonzero $X$ syndrome. Exact correction also requires that errors with the same syndrome reveal no logical information, which follows from the matrix elements below.

Let $d_{Z}$ be the minimum weight of a nontrivial ideal $Z$ logical operator, and let $\mathcal{E}_{Z}=\{Z^{z}:z\in\mathcal{S}\}$ be any error set for which $|z\oplus z^{\prime}|<d_{Z}$ for every pair $z,z^{\prime}\in\mathcal{S}$. For $v=z\oplus z^{\prime}$, commutation of $Z^{v}$ with the filter gives

$$\langle q_{\beta}|Z^{v}|q^{\prime}_{\beta}\rangle=\frac{\langle+|^{\otimes n}Z^{v\oplus\ell(q\oplus q^{\prime})}F_{\beta}^{2}|+\rangle^{\otimes n}}{Z_{\beta}}.$$

When $q\neq q^{\prime}$, a nonzero numerator would require $v\oplus\ell(q\oplus q^{\prime})\in\operatorname{row}H_{Z}$, because $F_{\beta}^{2}$ contains only products of measured checks. It would make $v$ a nontrivial ideal logical $Z$ operator, contradicting $|v|<d_{Z}$. For $q=q^{\prime}$, the result is independent of $q$. Hence

$$\boxed{\quad V_{\beta}^{\dagger}(Z^{z})^{\dagger}Z^{z^{\prime}}V_{\beta}=\langle\psi_{\beta}|Z^{z\oplus z^{\prime}}|\psi_{\beta}\rangle\,I_{K}.\quad}$$

This is the exact Knill–Laflamme condition [11] for $\mathcal{E}_{Z}$. In particular, all pure $Z$ errors of weight at most $\lfloor(d_{Z}-1)/2\rfloor$ remain exactly correctable, for every finite strength profile and in the projective limit. The result also covers channels with Kraus operators in the linear span of this error set.

A product of $B_{j}$ may change the physical state at finite strength; Eq. (S16) asserts a scalar *compression*, not that every $B_{j}$ acts as the identity on the imperfect subspace. Residual deformations from degenerate $Z$ errors nevertheless carry no logical information in this error set and can be removed by an unrestricted recovery. A usual syndrome-dependent Pauli correction alone need not return the state to the original imperfect subspace.

The $X$ sector has the opposite behavior. An $X_{x}$ error changes the signs of the $B_{j}$ it anticommutes with; finite-strength filtering leaves a nonzero overlap between error branches. As shown in Supplementary Lemma 2.1, that overlap is $\langle q_{\beta}|X_{x}|q^{\prime}_{\beta}\rangle=\delta_{qq^{\prime}}(-1)^{q\cdot g(x)}\kappa_{\beta}(x)$ and can depend on the logical input even for a single-site error [4]. This identifies the sector in which finite-strength preparation creates the recovery obstruction studied here. Restricting the subsequent channel to $X$ noise still tests preservation of arbitrary quantum superpositions and their reference entanglement. Combining the sector-specific results into a threshold for joint $X/Z$ noise, or allowing noisy syndrome-extraction circuits, is a further task and is not assumed in the present bounds.

### 1.4 Gauge measure and comparison of representatives

For a general CSS code, the probability of a computational-basis string $s\in\mathbb{F}_{2}^{n}$ in $|\psi_{\beta}\rangle$ is

$$\mathcal{S}_{\beta}(s)=-\sum_{j}\beta_{j}(-1)^{(H_{Z}s)_{j}},\qquad\pi_{\beta}(s)=\frac{e^{-\mathcal{S}_{\beta}(s)}}{2^{n}Z_{\beta}}.$$

The normalization is $\sum_{s}e^{-\mathcal{S}_{\beta}(s)}=2^{n}Z_{\beta}$; $Z_{\beta}$ is the quantum normalization defined in Eq. (S10). Diagonal quantum expectations therefore equal averages in this classical multispin measure, whose generalized Ising form is described in Ref. [12].

For representatives with difference $c=\ell_{1}\oplus\ell_{2}\in\operatorname{im}H_{Z}^{T}$, put $W=Z^{c}$. Expanding the check factors as in the high-temperature expansion [13, Sec. 4] and using $2^{-n}\sum_{s}(-1)^{v\cdot s}=\mathbf{1}_{\{v=0\}}$ gives

$$\langle W\rangle_{\beta}=\frac{\displaystyle\sum_{\begin{subarray}{c}a\in\mathbb{F}_{2}^{m_{Z}}\\ H_{Z}^{T}a=c\end{subarray}}\prod_{j:a_{j}=1}u_{j}}{\displaystyle\sum_{\begin{subarray}{c}a\in\mathbb{F}_{2}^{m_{Z}}\\ H_{Z}^{T}a=0\end{subarray}}\prod_{j:a_{j}=1}u_{j}},\qquad u_{j}=\tanh\beta_{j}.$$

The numerator sums over all products of measured checks implementing the change of representative; the denominator sums over their relations. This identity is exact for any check matrix, including redundant rows, and any nonnegative strength profile. It also shows $\langle W\rangle_{\beta}\geq 0$ for the all-plus branch. For a signed record, the same expansion replaces $u_{j}$ by $s_{j}u_{j}$; its weights need not be nonnegative.

For toric codes this multispin action becomes the $\mathbb{Z}_{2}$ lattice gauge action [12, 14]. All chains, cochains, homology groups, and intersection numbers below have coefficients in $\mathbb{F}_{2}$. The boundary of a chain is denoted by $\partial$, and the coboundary of a cochain by $\delta$. On the cubic torus $\mathbb{T}_{L}^{D}$, a computational-basis configuration is an edge cochain $s\in C^{1}(\mathbb{T}_{L}^{D};\mathbb{F}_{2})$, with $Z_{e}=(-1)^{s_{e}}$. Thus the plaquette operator $B_{p}=\prod_{e\in\partial p}Z_{e}$ has eigenvalue $(-1)^{(\delta s)_{p}}$. The squared amplitudes of $|\psi_{\beta}\rangle\propto\exp[\frac{1}{2}\sum_{p}\beta_{p}B_{p}]|+\rangle^{\otimes n}$ give the probability measure

$$\pi_{\beta}(s)=\frac{\exp\!\left[\sum_{p}\beta_{p}(-1)^{(\delta s)_{p}}\right]}{\displaystyle\sum_{s^{\prime}}\exp\!\left[\sum_{p}\beta_{p}(-1)^{(\delta s^{\prime})_{p}}\right]}.$$

Every diagonal Wilson expectation in the quantum state is therefore an expectation in this classical gauge measure. We count each unoriented plaquette once. The action $\beta_{p}B_{p}$ corresponds to $\widetilde{\beta}_{p}\mathbf{1}_{\{B_{p}=+1\}}$ with $\widetilde{\beta}_{p}=2\beta_{p}$ in the Potts-gauge convention of Refs. [15, 16]. The convention that counts both plaquette orientations in Ref. [17] instead has coupling $\beta_{\mathrm{FV}}=\beta/2$ for our uniform action.

###### Lemma 1.1 (Representative identity and comparison of encodings).

Let $\ell_{1}$ and $\ell_{2}$ be two $Z$ representatives such that $\ell_{1}\oplus\ell_{2}=\partial S$, and put $C=\ell_{1}\oplus\ell_{2}$. Then

$$Z^{\ell_{1}}Z^{\ell_{2}}=\prod_{p\in S}B_{p}=:W(C),\qquad\bigl\|(Z^{\ell_{1}}-Z^{\ell_{2}})|\varphi\rangle\bigr\|^{2}=2-2\langle W(C)\rangle_{\varphi}$$

for every normalized state $|\varphi\rangle$. Suppose that a normalized state $|\psi\rangle$ is a $+1$ eigenstate of an $X$ logical operator that anticommutes with both $Z^{\ell_{i}}$. Define $V_{i}|0\rangle_{L}=|\psi\rangle$ and $V_{i}|1\rangle_{L}=Z^{\ell_{i}}|\psi\rangle$. Both $V_{i}:\mathcal{H}_{L}\to\mathcal{H}_{Q}$ are isometries. In the common ordered logical basis $(|0\rangle_{L},|1\rangle_{L})$, with $w=\langle\psi|W(C)|\psi\rangle$, we have

$$V_{1}^{\dagger}V_{2}=\begin{pmatrix}1&0\\ 0&w\end{pmatrix},\qquad\|V_{1}-V_{2}\|_{\infty}^{2}=2(1-w).$$

###### Proof.

Multiplying the two strings cancels their common edges. Multiplying the plaquette boundaries in $S$ cancels every interior edge, leaving precisely $\partial S$. This proves the operator identity in Eq. (S20). Since the two strings are commuting Hermitian unitaries, the square of their difference is $2I-2W(C)$.

Let $\overline{X}$ be the logical operator in the hypothesis. The identities $\overline{X}|\psi\rangle=|\psi\rangle$ and $\overline{X}Z^{\ell_{i}}\overline{X}=-Z^{\ell_{i}}$ imply $\langle\psi|Z^{\ell_{i}}|\psi\rangle=0$. The two columns of each $V_{i}$ are therefore orthonormal. The same identities eliminate the off-diagonal entries of $V_{1}^{\dagger}V_{2}$; its remaining entries are $1$ and $w$. Consequently, $(V_{1}-V_{2})^{\dagger}(V_{1}-V_{2})=\operatorname{diag}(0,2-2w)$, proving Eq. (S21). ∎

For the states prepared with finite-strength measurements in this work, the specified $X$ logical commutes with every preparation filter and stabilizes $|+\rangle^{\otimes n}$. Equation (S21) thus applies before and after the boundary enhancement. It compares the two encoding maps in a common logical basis. In particular, its operator-norm bound also holds after tensoring the maps with an identity on any reference system. Recovery after noise is a separate question, governed by the reference–environment state.

The background figure also expresses this comparison as a state fidelity. For $|\phi_{i}\rangle=Z^{\ell_{i}}|\psi_{\beta}\rangle$, the squared fidelity is

$$F_{\rm rep}:=|\langle\phi_{1}|\phi_{2}\rangle|^{2}=|\langle W(C)\rangle_{\beta}|^{2}.$$

An area or perimeter law for the Wilson overlap therefore gives the corresponding decay of this squared fidelity. For parallel winding strings of length $L$ separated by $R=\Theta(L)$ on the square or cubic torus, the smaller filling has area $A_{\min}=L\min(R,L-R)=\Theta(L^{2})$, while the total boundary length is $P=2L$, provided both complementary separations are proportional to $L$. Thus a perimeter law can still give $F_{\rm rep}\to 0$ as $L\to\infty$ at fixed finite strength. The background figure separates the representative comparison in panel (b) from the bare large-loop laws in panel (c). At fixed $L$, changing $R$ changes the filling area but leaves $P=2L$ unchanged; it is distinct from increasing $L$ at fixed $R/L$. A perimeter law alone does not remove finite-separation corrections or specify the full $R$ dependence.

### 1.5 Exact area law in two dimensions

In two dimensions, a closed boundary has only two plaquette fillings on the torus. This simple geometry makes the Wilson expectation exactly calculable and exposes the obstruction to repairing it near the boundary alone. The uniform finite-torus expression is given in Ref. [13, Eq. (65)]; we retain distinct plaquette couplings below.

###### Lemma 1.2 (Exact inhomogeneous Wilson expectation in two dimensions).

On the connected square two-torus, let $\beta_{p}\geq 0$ and $u_{p}=\tanh\beta_{p}$. For a null-homologous one-cycle $C=\partial S$,

$$\langle W(C)\rangle_{\beta}=\frac{\displaystyle\prod_{p\in S}u_{p}+\prod_{p\in S^{c}}u_{p}}{\displaystyle 1+\prod_{p}u_{p}}.$$

Here $S^{c}$ is the complementary plaquette chain. The formula includes a disconnected pair of homologous winding strings. If every plaquette outside a protected set $\mathcal{P}_{r}$ has the same coupling $0<\beta<\infty$, then arbitrary nonnegative couplings inside $\mathcal{P}_{r}$ obey

$$0\leq\langle W(C)\rangle_{\beta}\leq(\tanh\beta)^{|S\setminus\mathcal{P}_{r}|}+(\tanh\beta)^{|S^{c}\setminus\mathcal{P}_{r}|}.$$

If each unprotected filling contains at least $cL^{2}$ plaquettes, (S24) gives the exponentially small upper bound

$$2\exp[-c|\log\tanh\beta|L^{2}],$$

also in the hard-protection limit.

###### Proof.

Expand every local factor as $e^{\beta_{p}B_{p}}=\cosh\beta_{p}(1+u_{p}B_{p})$, then sum over the edge spins. A product of plaquettes survives this sum precisely when its boundary vanishes. In the numerator with the insertion $W(C)$, it survives precisely when its boundary is $C$. On the connected two-torus the space of two-cycles consists of the empty chain and the full surface. Hence the denominator has exactly these two surviving terms, and the numerator has the two chains $S$ and $S^{c}$. Their common factors cancel, giving Eq. (S23).

The denominator is at least one and each protected factor satisfies $0\leq u_{p}\leq 1$. Dropping these factors yields Eq. (S24). Taking $u_{p}\uparrow 1$ on protected plaquettes proves the same bound for hard protection. At background $\beta=0$, the expectation is exactly zero whenever each complementary filling contains an unprotected plaquette. ∎

For two straight representatives separated by a distance proportional to $L$, tubes of width $r=o(L)$ leave order $L^{2}$ plaquettes in both complementary fillings. This unprotected-area condition is part of the statement: a protected set covering an entire filling is not covered by the no-go bound with extensive unprotected area.

For uniform strength on the two-torus, Eq. (S23) reduces to

$$\langle W(C)\rangle_{\beta}=\frac{u^{|S|}+u^{L^{2}-|S|}}{1+u^{L^{2}}},\qquad u=\tanh\beta.$$

In a simply connected planar box there are no nonempty two-cycles. The same expansion consequently gives

$$\langle W(C)\rangle_{\beta}=(\tanh\beta)^{|S|}.$$

This remains true in the infinite-plane limit for any fixed finite loop. For every $0<\beta<\infty$, its area tension is $-\log\tanh\beta>0$. On the torus the smaller of the two complementary areas controls the exponent. In particular, loops with both areas proportional to $L^{2}$ decay exponentially in $L^{2}$. There is no finite $\beta$ at which the bare two-dimensional Wilson observable acquires a perimeter law. These statements concern fixed $\beta$; their conclusion must not be interchanged with a limit in which $\beta$ grows with $L$.

### 1.6 Three dimensions: the high-temperature area bound

The gauge representation also shows why a different behavior is possible in three dimensions. There are now many plaquette surfaces with the same boundary. On a finite cubic box with free boundary conditions, or on a finite cubic torus for a null-homologous $C$, expansion of each factor $e^{\beta B_{p}}$ gives the exact formula

$$\langle W(C)\rangle_{\beta}=\frac{\displaystyle\sum_{S:\,\partial S=C}u^{|S|}}{\displaystyle\sum_{T:\,\partial T=0}u^{|T|}},\qquad u=\tanh\beta.$$

The common factors $2^{n}\prod_{p}\cosh\beta$ cancel. The sums are over binary plaquette chains; surfaces need not be embedded or orientable.

###### Lemma 1.3 (Area bounds at sufficiently small strength).

Let $C$ be a simple loop in a cubic box and let $A(C)$ be the smallest number of plaquettes in a filling of $C$. There are numerical constants $c_{0},c_{1}$, independent of the box and the loop, such that, when $c_{1}\tanh\beta<1$,

$$(\tanh\beta)^{A(C)}\leq\langle W(C)\rangle_{\beta}\leq\frac{c_{0}[c_{1}\tanh\beta]^{A(C)}}{1-c_{1}\tanh\beta}.$$

For a planar rectangle in the infinite lattice, $A(C)$ is its usual area.

###### Proof.

Choose a minimum filling $S_{0}$. Symmetric difference with $S_{0}$ bijects closed chains $T$ with chains having boundary $C$. For $0<u<1$, the inequality $|S_{0}\oplus T|\leq|S_{0}|+|T|$ implies that the numerator of Eq. (S27) is at least $u^{A(C)}$ times its denominator. This proves the lower bound without an independence assumption.

For the upper bound, make plaquettes adjacent when they share an edge. Each connected component of a plaquette chain has a boundary that is a cycle, and distinct components have disjoint boundary edges. Each component boundary is therefore a subcycle of $C$. Since a simple loop has no nonempty proper subcycle, exactly one component has boundary $C$; every other component is closed. Denote the former component by $S_{1}$. Removing it leaves a closed chain disjoint from $S_{1}$. Dropping this disjointness restriction bounds the numerator by

$$\left(\sum_{S_{1}\ \text{ connected}:\,\partial S_{1}=C}u^{|S_{1}|}\right)\left(\sum_{T:\,\partial T=0}u^{|T|}\right).$$

The denominator cancels. A component $S_{1}$ must contain a plaquette incident on a fixed edge of $C$. The plaquette adjacency graph has bounded degree, so the number of such connected sets of size $m$ is at most $c_{0}c_{1}^{m}$. One way to obtain this bound is to encode a spanning tree by a depth-first walk of length at most $2m$ on this graph. Summing over $m\geq A(C)$ gives Eq. (S28); the case $\beta=0$ follows by continuity. Projection onto the plane of a rectangular loop shows that every filling uses at least one plaquette above each unit square of the rectangle, proving the final assertion. ∎

The surface sum establishes an area-law interval: producing a Wilson boundary costs a number of plaquettes proportional to its minimum filling area. Uniformity in the containing box carries this conclusion to the thermodynamic limit. The constants do not locate the transition.

### 1.7 Three dimensions: the low-temperature perimeter bound

At large $\beta$, it is more useful to count violated plaquettes. Mark a dual edge whenever its primal plaquette has $B_{p}=-1$. The product of the six plaquettes around every cube is one, so an even number of marked dual edges meets each dual vertex. The marked edges therefore form closed networks. Each violated plaquette carries the relative weight $e^{-2\beta}$.

The elementary expansion below is taken in simply connected boxes with flat exterior boundary conditions, followed by the infinite-volume limit. Equivalently, it is the gas of finite closed dual networks with a cutoff on their support. The gauge-to-defect map has fibers of equal size, and every such network has a filling in a simply connected box; hence these weights give the gauge measure. Winding networks on a finite torus impose an additional global constraint. Their contribution is treated in Supplementary Note 4, rather than dropped here.

###### Lemma 1.4 (Perimeter bounds at sufficiently large strength).

For all sufficiently large fixed $\beta$, there are constants $0<c_{\beta}\leq C_{\beta}<\infty$ such that every simple finite loop in the infinite cubic lattice satisfies

$$e^{-C_{\beta}|C|}\leq\langle W(C)\rangle_{\beta}\leq e^{-c_{\beta}|C|}.$$

The constants can be chosen with $c_{\beta},C_{\beta}$ both of order $e^{-8\beta}$ as $\beta\to\infty$.

###### Proof.

First we prove the upper bound directly in the spin variables. Choose a subset $J$ of the edges of $C$ such that no plaquette contains two edges of $J$. An edge shares a plaquette with at most twelve other edges, so a greedy choice gives $|J|\geq|C|/13$. Conditional on all other spins, the spins in $J$ are independent. Each sees a field of magnitude at most $4\beta$, because an edge belongs to four plaquettes. Consequently,

$$|\langle W(C)\rangle_{\beta}|\leq(\tanh 4\beta)^{|J|}\leq(\tanh 4\beta)^{|C|/13}.$$

The Wilson expectation is nonnegative: expansion in plaquette subsets has nonnegative coefficients both for free boundaries and for exterior edge spins fixed to $+1$. Thus one may take $c_{\beta}=-\frac{1}{13}\log\tanh 4\beta$.

For the lower bound, call a nonempty connected closed dual network $\gamma$ a polymer. Distinct polymers are compatible when they share no dual vertex, and their activities are $z(\gamma)=e^{-2\beta|\gamma|}$. There is a constant $a_{0}$ such that at most $a_{0}^{m}$ polymers of $m$ edges contain a given dual vertex. Every polymer has at least four edges and at most $|\gamma|$ vertices. For sufficiently large $\beta$,

$$\sum_{\gamma^{\prime}:\,\gamma^{\prime}\ \text{ incompatible with}\ \gamma}|z(\gamma^{\prime})|e^{|\gamma^{\prime}|}\leq|\gamma|\sum_{m\geq 4}(a_{0}e^{1-2\beta})^{m}\leq|\gamma|.$$

This is the standard polymer convergence criterion [18]. It guarantees absolute convergence of the connected-cluster expansion of the logarithm of the partition function; the sum of absolute cluster weights containing a specified polymer $\gamma$ is bounded by $|z(\gamma)|e^{|\gamma|}$. The same estimate holds if any activities are multiplied by signs.

Choose a plaquette filling $S$ of $C$. Inserting $W(C)$ multiplies each polymer activity by $(-1)^{|\gamma\cap S^{*}|}$, where $S^{*}$ denotes the dual edges crossing $S$. Thus the logarithm of the Wilson expectation is the difference of two convergent cluster expansions. A contributing cluster must contain a polymer with odd intersection with $S^{*}$. Marking one such polymer and applying the preceding bound gives

$$|\log\langle W(C)\rangle_{\beta}|\leq 2\sum_{\gamma:\,|\gamma\cap S^{*}|\ \text{ odd}}e^{-(2\beta-1)|\gamma|}.$$

At $\beta=\infty$ the Wilson expectation is one. Absolute convergence makes the twisted partition function nonzero, so continuity fixes a real logarithm throughout this large-$\beta$ interval.

An odd-intersection polymer of size $m$ must approach $C$ within distance of order $m$. Indeed, its coordinate bounding box has diameter at most of order $m$. If this box were disjoint from $C$, the closed network would bound inside the box, and its intersection with any filling of $C$ would be even. There are at most $a_{1}|C|(m+1)^{3}$ possible root vertices within this distance of $C$. Counting the polymers from these vertices in Eq. (S31) therefore gives

$$|\log\langle W(C)\rangle_{\beta}|\leq 2a_{1}|C|\sum_{m\geq 4}(m+1)^{3}(a_{0}e^{1-2\beta})^{m}.$$

The series converges under a sufficiently strong version of Eq. (S30). It supplies $C_{\beta}$ and is of order $e^{-8\beta}$. The direct upper bound has the same order since $-\log\tanh 4\beta\sim 2e^{-8\beta}$. Uniform convergence permits the infinite-volume limit. ∎

This argument displays the geometric reason for the perimeter: a small closed defect network can link a filling only near its boundary. An intersection deep in the interior requires a larger network. More precise low-temperature coefficients, including corner and bottleneck corrections, are supplied by Forsström and Viklund [17]. We use only the coarse bounds above; an expansion controlled at large $\beta$ is not being extrapolated to the transition.

### 1.8 The full strict phases and the dual parameter

The expansions explain the two decay mechanisms but leave an intermediate range of measurement strengths unresolved. The sharp-transition theorem supplies the laws throughout both strict phases. Let $p_{c}^{\rm FK}(\mathbb{Z}^{3},2)$ be the critical edge parameter of the Fortuin–Kasteleyn random-cluster model on $\mathbb{Z}^{3}$ with cluster weight two [19, 20], and define $\beta_{c}$ by

$$\frac{2}{e^{2\beta_{c}}+1}=p_{c}^{\rm FK}(\mathbb{Z}^{3},2).$$

For axis-parallel rectangular loops $C_{j}$ whose two side lengths diverge and whose minimum side divided by the logarithm of their maximum side tends to infinity, Theorem 5 of Duncan and Schweinhart [15] implies

$$\displaystyle-\frac{\log\langle W(C_{j})\rangle_{\beta}}{A(C_{j})} \displaystyle\longrightarrow\sigma_{\beta}>0, \displaystyle 0<\beta<\beta_{c},$$

$$\displaystyle-\frac{\log\langle W(C_{j})\rangle_{\beta}}{|C_{j}|} \displaystyle\longrightarrow\tau_{\beta}>0, \displaystyle\beta>\beta_{c}.$$

Here the expectations are thermodynamic gauge expectations. The $q=2$ statement is unconditional; the dual Ising surface-tension threshold equals its critical threshold, as used in the cited theorem. No assertion at $\beta=\beta_{c}$ is required.

For clarity, the parameter conversion follows directly from

$$e^{\beta B_{p}}=e^{-\beta}e^{2\beta\mathbf{1}_{\{B_{p}=+1\}}}.$$

Thus the Potts-gauge coupling in the reference is $2\beta$. The primal plaquette occupation parameter is $1-e^{-2\beta}$, and duality sends it to $2/(e^{2\beta}+1)$, giving Eq. (S32). Increasing the measurement strength decreases the dual parameter. The strict perimeter-law interval is consequently the subcritical interval of the dual random-cluster model.

Equation (S33) concerns rectangular loops in an infinite-volume measure. The two distant winding representatives in our restoration result live on a finite torus and form a different loop family. Their estimate is proved with the finite-torus dual law and its topological correction in Supplementary Note 4. This is the step that allows the full strict condition $\beta>\beta_{c}$ to be used in the restoration theorem.

## Supplementary Note 2: AQEC theory and finite-strength logical leakage

Finite-strength preparation leaves a residual overlap between a codeword and a local error acting on it. This overlap makes local reduced states depend on the logical input and allows subsequent noise to transfer logical information to its environment. We first derive the overlap and the corresponding single-site leakage. Bounds for several sites then show why vanishing leakage requires increasing measurement strength even when each single-site signal tends to zero.

All logarithms are natural. There are $n$ physical qubits and $m_{Z}$ measured $Z$ checks, with binary check matrix $H_{Z}$. Physical error supports are identified with vectors in $\mathbb{F}_{2}^{n}$, and addition of supports means symmetric difference. For selected independent logical representatives $\ell_{1},\ldots,\ell_{k}$, set

$$\sigma(x)=\operatorname{supp}(H_{Z}x),\qquad g(x)=\bigl(|x\cap\ell_{1}|,\ldots,|x\cap\ell_{k}|\bigr)\pmod{2},\qquad\chi_{q}(x)=(-1)^{q\cdot g(x)}.$$

Thus $\sigma(x)$ records the measured checks that anticommute with $X_{x}$, whereas $g(x)$ records its commutation signs with the selected logical representatives. Here $q\in\mathbb{F}_{2}^{k}$ labels a logical basis state and $K=2^{k}$ is the logical Hilbert-space dimension. System subscripts $L$, $Q$, $R$, and $E$ denote the logical input, the physical qubits, an untouched reference, and the physical-noise environment, respectively. In subscripts, $\beta$ abbreviates the full profile $\boldsymbol{\beta}=(\beta_{j})$. A scalar $\beta$ in a bound is the common strength of the checks specified in that statement. Unless stated otherwise, all strengths are finite and nonnegative. The toric examples use the standard periodic square or cubic lattice with side length $L\geq 3$.

### 2.1 The recovery task and normalized AQEC matrices

An encoding isometry $V:\mathcal{H}_{L}\to\mathcal{H}_{Q}$, with $\mathcal{H}_{L}\simeq\mathbb{C}^{K}$ and $\mathcal{H}_{Q}=(\mathbb{C}^{2})^{\otimes n}$, maps an arbitrary logical input into the full physical system and fixes its code subspace. For our construction $V=V_{\beta}$. Write $\mathcal{V}(\rho)=V\rho V^{\dagger}$. A physical channel $\mathcal{N}(\rho)=\sum_{x}E_{x}\rho E_{x}^{\dagger}$ is exactly correctable when a completely positive trace-preserving recovery $\mathcal{R}$ satisfies $\mathcal{R}\mathcal{N}\mathcal{V}=\operatorname{id}_{L}$. This equality protects arbitrary logical inputs and their correlations with an untouched reference. The Knill–Laflamme condition [11] is

$$V^{\dagger}E_{x}^{\dagger}E_{y}V=\lambda_{xy}I_{K}.$$

Thus overlaps between error branches may reveal an error syndrome, but must not depend on the unknown logical input. The condition includes both equality of diagonal logical matrix elements and vanishing of the off-diagonal elements.

For a physical input $|\phi\rangle_{Q}$, a Stinespring dilation of the noise [21, Sec. 2.2.2] $|\phi\rangle_{Q}\mapsto\sum_{x}E_{x}|\phi\rangle_{Q}|x\rangle_{E}$ has complementary output

$$[\widehat{\mathcal{N}}\mathcal{V}(\rho)]_{xy}=\operatorname{Tr}(\rho V^{\dagger}E_{y}^{\dagger}E_{x}V).$$

Equation (S35) is therefore equivalent to an environment state independent of $\rho$. This is the information–disturbance formulation of correction [22, 23, 24, 25]. The environment here belongs to the subsequent physical noise. It is separate from the fixed all-plus preparation record.

To quantify approximate correction, prepare $|\Phi_{K}\rangle=K^{-1/2}\sum_{q}|q\rangle_{R}|q\rangle_{L}$ and let $\rho_{RE}$ be its reference–environment state after encoding and noise. Its reference marginal is $I_{R}/K$. Following Ref. [4], define normalized matrices on the product basis $|q\rangle_{R}|x\rangle_{E}$ by

$$\displaystyle(\Lambda+B)_{xy,qq^{\prime}} \displaystyle=\frac{1}{K}\langle q|_{L}V^{\dagger}E_{x}^{\dagger}E_{y}V|q^{\prime}\rangle_{L},$$

$$\displaystyle\Lambda_{xy,qq^{\prime}} \displaystyle=\frac{\delta_{qq^{\prime}}}{K^{2}}\operatorname{Tr}(V^{\dagger}E_{x}^{\dagger}E_{y}V).$$

The subscript $xy,qq^{\prime}$ denotes row $(q,x)$ and column $(q^{\prime},y)$. Direct partial trace shows that these matrices are $\rho_{RE}^{T}$ and $(I_{R}/K\otimes\rho_{E})^{T}$, respectively. The transpose is a full transpose in this product basis; it preserves positivity, relative entropy, and trace norm. In particular, $\Lambda+B$ and $\Lambda$ are density matrices, and $B$ is their traceless Hermitian difference. In particular, both partial traces of $B$ vanish. The normalization in Eq. (S37) is retained when the number of selected logical qubits grows.

The standard AQEC entropy and its accompanying trace-distance defect are

$$D_{\mathrm{AQEC}}=D(\Lambda+B\|\Lambda)=I(R:E),\qquad\varepsilon=\tfrac{1}{2}\|B\|_{1}.$$

Here $D(\rho\|\sigma)=\operatorname{Tr}[\rho(\log\rho-\log\sigma)]$ and $I(R:E)=S(\rho_{R})+S(\rho_{E})-S(\rho_{RE})$. If $Q$ is the physical output, purity of $RQE$ also gives

$$D_{\mathrm{AQEC}}=\log K+S(\rho_{E})-S(\rho_{Q})=\log K-I_{c}(I_{K}/K,\mathcal{N}\mathcal{V}),$$

where the coherent information is $I_{c}=S(\rho_{Q})-S(\rho_{E})$. The AQEC entropy is the coherent information lost relative to its noiseless value [22, 23]; it is not the Shannon entropy of the error distribution.

Our recovery criterion is the optimal entanglement fidelity for the maximally mixed input on the entire selected register [26]:

$$F_{e}^{\star}=\sup_{\mathcal{R}}\langle\Phi_{K}|(\operatorname{id}_{R}\otimes\mathcal{R}\mathcal{N}\mathcal{V})(|\Phi_{K}\rangle\langle\Phi_{K}|)|\Phi_{K}\rangle.$$

The recovery acts on all of $Q$, outputs the logical register, and may depend on the code and noise but not on the logical input. Purification relates this task to environmental decoupling:

$$F_{e}^{\star}=\max_{\xi_{E}}F\!\left(\rho_{RE},\frac{I_{R}}{K}\otimes\xi_{E}\right),\qquad F(\rho,\sigma)=\|\sqrt{\rho}\sqrt{\sigma}\|_{1}^{2}.$$

The maximization is over environment density matrices, and fidelity is squared throughout. A proof of both directions and quantitative trace-distance bounds is given in Lemma 2.9. This establishes the existence of recovery, without assuming an efficient decoding algorithm or a recovery confined to the enhanced region.

The lower bounds below use independent $X$ noise with fixed $0<p<1$. The recovery upper bounds in Supplementary Note 3 require only $\Pr[A\subseteq\operatorname{supp}(x)]\leq\eta^{|A|}$ and therefore allow correlated local stochastic noise. A probability upper bound alone also allows the identity channel; it cannot imply nonzero leakage. This is why the lower and upper bounds have different noise assumptions.

### 2.2 The encoding and its overlap kernel

The preparation filter commutes with complementary logical $X$ operators. Their exact eigenvalues keep distinct logical basis states orthogonal, although the measured $Z$ checks are no longer sharp. Consequently every $X$-error overlap reduces to a logical sign times one scalar kernel.

###### Lemma 2.1 (Encoding isometry and logical matrix elements).

Let $\ell_{1},\ldots,\ell_{k}$ represent $Z$ logical operators that are independent modulo the $Z$-stabilizer space. The map

$$V_{\beta}|q\rangle_{L}=|q_{\beta}\rangle:=Z^{\ell(q)}|\psi_{\beta}\rangle,\qquad\ell(q)=\bigoplus_{a=1}^{k}q_{a}\ell_{a},\qquad q\in\mathbb{F}_{2}^{k},$$

is an isometry from a register of dimension $K=2^{k}$. Applying the preparation filter to $V_{0}$ has success probability independent of the logical input, including coherent superpositions and inputs entangled with a reference. For every physical $X$ error,

$$\langle q_{\beta}|X_{x}|q^{\prime}_{\beta}\rangle=\delta_{qq^{\prime}}\chi_{q}(x)\kappa_{\beta}(x),\qquad\kappa_{\beta}(x)=\langle\psi_{\beta}|X_{x}|\psi_{\beta}\rangle.$$

###### Proof.

Choose complementary logical operators $\overline{X}_{a}$ whose binary commutation pairing with the selected $Z$ logicals is $\delta_{ab}$. Each $\overline{X}_{a}$ commutes with all measured checks and stabilizes $|+\rangle^{\otimes n}$. It therefore has eigenvalue $(-1)^{q_{a}}$ on $|q_{\beta}\rangle$. Different logical labels belong to orthogonal joint eigenspaces. All codewords have the same norm because $Z^{\ell(q)}$ is unitary, proving the isometry claim. Since $X_{x}$ commutes with every $\overline{X}_{a}$, it cannot connect different logical labels. Commuting it through $Z^{\ell(q)}$ gives the diagonal matrix element in Eq. (S43).

To check the normalization of postselection, define

$$F_{\beta}=\exp\!\left(\frac{1}{2}\sum_{j}\beta_{j}B_{j}\right),\qquad V_{0}|q\rangle_{L}=Z^{\ell(q)}|+\rangle^{\otimes n},\qquad Z_{\beta}=\langle+|^{\otimes n}F_{\beta}^{\dagger}F_{\beta}|+\rangle^{\otimes n}.$$

Expanding $F_{\beta}^{\dagger}F_{\beta}$ into products of checks gives

$$V_{0}^{\dagger}F_{\beta}^{\dagger}F_{\beta}V_{0}=Z_{\beta}I_{K},\qquad V_{\beta}=Z_{\beta}^{-1/2}F_{\beta}V_{0}.$$

Every diagonal entry is $Z_{\beta}$. For $q\neq q^{\prime}$, the off-diagonal entry vanishes: $\ell(q\oplus q^{\prime})$ is a nontrivial logical class, so no product of $Z$ checks can cancel it inside an expectation in $|+\rangle^{\otimes n}$. Consequently a physically normalized Kraus operator $cF_{\beta}$ succeeds with probability $|c|^{2}Z_{\beta}$ on every logical density operator. Equation (S45), tensored with the identity on a reference, also proves the assertion for entangled inputs. ∎

The choice of representatives specifies the encoding map itself. For example, when two representatives of one ideal logical class use the same $|\psi_{\beta}\rangle$ as their logical zero state, their encoding maps obey

$$V_{1}^{\dagger}V_{2}=\operatorname{diag}\bigl(1,\langle Z^{\ell_{1}}Z^{\ell_{2}}\rangle_{\beta}\bigr).$$

Both maps act on the same logical input and have the same full physical output space, but their image subspaces need not coincide at finite strength. Recovery is therefore specified relative to a chosen encoding map.

###### Lemma 2.2 (Exact overlap kernel).

Let $\mathcal{R}_{Z}=\ker H_{Z}^{T}$ be the space of check redundancies and put $u_{j}=\tanh\beta_{j}$. Then

$$\kappa_{\beta}(x)=\left(\prod_{j\in\sigma(x)}\operatorname{sech}\beta_{j}\right)\frac{\displaystyle\sum_{\begin{subarray}{c}a\in\mathcal{R}_{Z}\\ \operatorname{supp}(a)\cap\sigma(x)=\varnothing\end{subarray}}\prod_{j:a_{j}=1}u_{j}}{\displaystyle\sum_{a\in\mathcal{R}_{Z}}\prod_{j:a_{j}=1}u_{j}},$$

and

$$\exp\!\left(-\sum_{j\in\sigma(x)}\beta_{j}\right)\leq\kappa_{\beta}(x)\leq\prod_{j\in\sigma(x)}\operatorname{sech}\beta_{j}.$$

For a single edge in the standard periodic toric codes of side length $L\geq 3$, uniform preparation gives

$$\kappa_{\beta}^{\mathrm{2D}}(e)=\frac{\operatorname{sech}^{2}\beta}{1+(\tanh\beta)^{L^{2}}},\qquad e^{-4\beta}\leq\kappa_{\beta}^{\mathrm{3D}}(e)\leq\operatorname{sech}^{4}\beta.$$

###### Proof.

Write $|+\rangle=|+\rangle^{\otimes n}$ for this proof. Moving $X_{x}$ through the preparation filter reverses the signs of precisely the checks in $\sigma(x)$. Those checks cancel between the two half-strength filters; the others add. Since $X_{x}|+\rangle=|+\rangle$,

$$\kappa_{\beta}(x)=\frac{\langle+|\exp(\sum_{j\notin\sigma(x)}\beta_{j}B_{j})|+\rangle}{\langle+|\exp(\sum_{j}\beta_{j}B_{j})|+\rangle}.$$

In the expansion $e^{\beta_{j}B_{j}}=\cosh\beta_{j}(1+u_{j}B_{j})$, a product of checks has nonzero expectation exactly when its binary indicator belongs to $\ker H_{Z}^{T}$. This proves Eq. (S47). All redundancy weights are nonnegative, and restricting the redundancy sum can only decrease it, proving the upper bound.

For the lower bound, simultaneous diagonalization of the commuting checks gives

$$\exp\!\left(\sum_{j}\beta_{j}B_{j}\right)\leq\exp\!\left(\sum_{j\in\sigma(x)}\beta_{j}\right)\exp\!\left(\sum_{j\notin\sigma(x)}\beta_{j}B_{j}\right).$$

Taking the $|+\rangle$ expectation and using Eq. (S50) proves the lower bound. In two dimensions the plaquette redundancies are the empty set and the entire torus. Removing the two plaquettes incident on an edge leaves only the empty redundancy. In three dimensions an edge meets four plaquettes, so Eq. (S48) directly gives Eq. (S49). ∎

### 2.3 Standard subsystem variance

A local observer can detect imperfect encoding when the reduced state depends on the logical input. Subsystem variance measures the largest such dependence relative to the code average; it is a property of the encoding before a noise channel is specified.

Subsystem variance uses the reduced maximally mixed code state as its comparator [27]. For a fixed physical region $A$, the definition in the main text can equivalently be written

$$\varepsilon_{\rm SV}(A)=\max_{\rho_{L}}\left\|\operatorname{Tr}_{A^{c}}(V_{\beta}\rho_{L}V_{\beta}^{\dagger})-\operatorname{Tr}_{A^{c}}(P_{\beta}/K)\right\|_{1}.$$

Convexity makes maximization over pure inputs equivalent to maximization over density matrices. Here $P_{\beta}=V_{\beta}V_{\beta}^{\dagger}$ is the code projector, as in the main text. The convention uses the full trace norm, without $1/2$. Maximizing this quantity over the connected regions of a prescribed maximum size gives the subsystem-variance parameter of Ref. [27]. At fixed $A$, it measures the input dependence of that region, including dependence on logical superpositions. If it vanishes exactly, the channel to $A$ is constant. Since this channel is complementary to erasure of $A$, exact correction from $A^{c}$ follows from Eq. (S36). Approximate bounds must retain the specified noise channel: erasure and stochastic $X$ noise sample the encoded state differently.

###### Lemma 2.3 (Subsystem variance of a physical site).

For a site $e$ with $g(e)\neq 0$, the finite-strength CSS encoding satisfies

$$\varepsilon_{\rm SV}(\{e\})\geq\kappa_{\beta}(e).$$

For the edge-qubit toric codes, equality holds for every nonnegative strength profile. In particular, at uniform finite strength,

$$\begin{split}\varepsilon_{\rm SV}^{\mathrm{2D}}(\{e\})&=\frac{\operatorname{sech}^{2}\beta}{1+\tanh^{L^{2}}\beta}\geq e^{-2\beta},\\ e^{-4\beta}\leq\varepsilon_{\rm SV}^{\mathrm{3D}}(\{e\})&=\kappa_{\beta}^{\mathrm{3D}}(e)\leq\operatorname{sech}^{4}\beta.\end{split}$$

For a toric edge with $g(e)=0$, its subsystem variance is zero.

###### Proof.

The character $\chi_{q}(e)$ takes both signs equally often when $g(e)\neq 0$. Equation (S43) consequently gives

$$V_{\beta}^{\dagger}X_{e}V_{\beta}=\kappa_{\beta}(e)\sum_{q}\chi_{q}(e)|q\rangle_{L}\langle q|_{L},\qquad\operatorname{Tr}(X_{e}P_{\beta}/K)=0.$$

Choose a logical basis state with $\chi_{q}(e)=1$. The expectation of $X_{e}$ in the difference entering Eq. (S52) is $\kappa_{\beta}(e)$. Since $\|X_{e}\|_{\infty}=1$, trace-norm duality proves the general CSS lower bound.

For toric codes, every codeword is stabilized by every $X$ star. A star incident on $e$ anticommutes with $Y_{e}$ and $Z_{e}$, so their compressions vanish on the entire code subspace:

$$V_{\beta}^{\dagger}Y_{e}V_{\beta}=V_{\beta}^{\dagger}Z_{e}V_{\beta}=0.$$

This statement holds for arbitrary superpositions, not only for basis codewords. For any logical density matrix it gives

$$\operatorname{Tr}_{\{e\}^{c}}(V_{\beta}\rho_{L}V_{\beta}^{\dagger})=\frac{1}{2}\left[I+\kappa_{\beta}(e)\sum_{q}(\rho_{L})_{qq}\chi_{q}(e)X_{e}\right].$$

The code-average marginal is $I/2$ when $g(e)\neq 0$, and $\sum_{q}(\rho_{L})_{qq}\chi_{q}(e)$ ranges over $[-1,1]$. The trace norm of the difference from $I/2$ is therefore at most $\kappa_{\beta}(e)$, with equality at either endpoint. Equation (S49) gives the displayed uniform-strength results. If $g(e)=0$, the sum is always one, so every input has the same reduced state and the variance vanishes. ∎

### 2.4 The complementary channel and replica identities

The complementary channel determines how the local input dependence enters the environment. For stochastic $X$ noise, its matrix elements are given directly by the same overlap kernel. This form also yields exact replica partition functions at finite size. The construction below extends the toric-code replica calculation of Ref. [4, Sec. V and Appendix C] to the present CSS register and nonuniform strengths.

For stochastic $X$ noise with distribution $P(x)$, use the Stinespring isometry

$$|\phi\rangle_{Q}\longmapsto\sum_{x}\sqrt{P(x)}X_{x}|\phi\rangle_{Q}|x\rangle_{E}.$$

Encoding half of the maximally entangled state of a $K$-dimensional register gives

$$|\Omega\rangle=\frac{1}{\sqrt{K}}\sum_{q,x}\sqrt{P(x)}|q\rangle_{R}X_{x}|q_{\beta}\rangle_{Q}|x\rangle_{E}.$$

Tracing out the physical output $Q$ and using Eq. (S43) makes $\rho_{RE}$ classical on $R$ in the $q$ basis. We use the normalized AQEC matrices and entropy from Eqs. (S37) and (S38). Their entries, with the logical indices last, are

$$\displaystyle(\Lambda+B)_{xy,qq^{\prime}} \displaystyle=\frac{\delta_{qq^{\prime}}}{K}\sqrt{P(x)P(y)}\chi_{q}(x\oplus y)\kappa_{\beta}(x\oplus y),$$

$$\displaystyle\Lambda_{xy,qq^{\prime}} \displaystyle=\frac{\delta_{qq^{\prime}}}{K}\sqrt{P(x)P(y)}\kappa_{\beta}(x\oplus y)\mathbf{1}_{\{g(x\oplus y)=0\}}.$$

The second line uses orthogonality of the characters under uniform $q$. In particular $\operatorname{Tr}_{R}B=0$. Equivalently,

$$\rho_{RE}=\frac{1}{K}\sum_{q}|q\rangle_{R}\langle q|_{R}\otimes\rho_{E}^{q},\quad\rho_{E}=\frac{1}{K}\sum_{q}\rho_{E}^{q},\quad D_{\mathrm{AQEC}}=S(\rho_{E})-\frac{1}{K}\sum_{q}S(\rho_{E}^{q}).$$

This is the Holevo information of the conditional environment ensemble [28], hence $D_{\mathrm{AQEC}}\leq\log K$ for this model. The error-label diagonal is $P(x)$ for every $q$, and all logical dependence resides in the off-diagonal entries. Classicality on $R$ does not make the recovery task classical: different $\rho_{E}^{q}$ suppress coherence between the corresponding physical logical sectors. Although the physical channel is a stochastic mixture of Pauli errors, its complementary output retains coherences between error labels. Dephasing those labels would discard the very information measured by these bounds.

###### Lemma 2.4 (Replica identities at finite size).

For an integer $m\geq 2$, put $x^{(m+1)}=x^{(1)}$ and $d_{\alpha}=x^{(\alpha)}\oplus x^{(\alpha+1)}$. Then

$$\displaystyle K^{m-1}\operatorname{Tr}(\Lambda+B)^{m} \displaystyle=\sum_{x^{(1)},\ldots,x^{(m)}}\prod_{\alpha=1}^{m}P(x^{(\alpha)})\kappa_{\beta}(d_{\alpha}),$$

$$\displaystyle K^{m-1}\operatorname{Tr}\Lambda^{m} \displaystyle=\sum_{x^{(1)},\ldots,x^{(m)}}\prod_{\alpha=1}^{m}P(x^{(\alpha)})\kappa_{\beta}(d_{\alpha})\mathbf{1}_{\{g(d_{\alpha})=0\}}.$$

At every finite system size,

$$D_{\mathrm{AQEC}}=\left.\frac{d}{dm}\log\frac{\operatorname{Tr}(\Lambda+B)^{m}}{\operatorname{Tr}\Lambda^{m}}\right|_{m=1}.$$

###### Proof.

Multiply the matrix blocks around the replica cycle. Their character product equals one because $\bigoplus_{\alpha}d_{\alpha}=0$. The logical sum then contributes $K$, and every error probability appears as two square roots, giving one $P(x^{(\alpha)})$ per replica. This proves the integer identities.

For real $m$ near one, define the powers through the spectra of the finite matrices. Since both matrices have trace one, the derivative in Eq. (S65) is $\operatorname{Tr}[(\Lambda+B)\log(\Lambda+B)]-\operatorname{Tr}(\Lambda\log\Lambda)$. The support of $\rho_{RE}$ lies in $\mathcal{H}_{R}\otimes\operatorname{supp}\rho_{E}$. On this support, $\log\Lambda=-(\log K)I+I_{R}\otimes\log\rho_{E}^{T}$. Both $\operatorname{Tr}B=0$ and $\operatorname{Tr}_{R}B=0$, so $\operatorname{Tr}(B\log\Lambda)=0$. The derivative is therefore exactly the relative entropy in Eq. (S38). This spectral definition supplies the real-$m$ derivative; the integer replica sums by themselves do not justify an analytic continuation after a thermodynamic or dilute-noise limit. ∎

The replica sums have a local classical-spin representation. For $z=(z_{1},\ldots,z_{n})\in\{\pm 1\}^{n}$, let $b_{j}(z)=\prod_{i:(H_{Z})_{ji}=1}z_{i}$ be the classical value of check $j$. The normalization in Eq. (S44) is $Z_{\beta}=2^{-n}\sum_{z}\exp[\sum_{j}\beta_{j}b_{j}(z)]$. Since a check survives in Eq. (S50) precisely when $(H_{Z}d_{\alpha})_{j}=0$, Eq. (S63) becomes

$$\displaystyle K^{m-1}\operatorname{Tr}(\Lambda+B)^{m} \displaystyle=\frac{1}{(2^{n}Z_{\beta})^{m}}\sum_{\{x^{(\alpha)},z^{(\alpha)}\}}\prod_{\alpha=1}^{m}P(x^{(\alpha)})$$

$$\displaystyle\qquad\times\exp\!\left\{\sum_{\alpha,j}\frac{\beta_{j}}{2}\left[1+(-1)^{(H_{Z}d_{\alpha})_{j}}\right]b_{j}(z^{(\alpha)})\right\}.$$

The expression for $K^{m-1}\operatorname{Tr}\Lambda^{m}$ inserts $\prod_{\alpha}\mathbf{1}_{\{g(d_{\alpha})=0\}}$ into the same sum. For independent noise, $P(x^{(\alpha)})$ also factors over physical sites. Thus Eq. (S66) is a classical partition function with local check interactions between adjacent replicas. In toric codes, the variables $z_{i}$ live on edges and $b_{j}$ is a plaquette product, giving the gauge-theory form. This is the direct extension of the replica mapping in Ref. [4] to the check structure and nonuniform strengths considered here. The two partition functions share all local weights; the product comparator additionally forbids replica differences with nonzero logical parity.

The simplest such contribution has a single flip $e$ in one replica and no errors in the others. The two adjacent error differences then both equal $e$, giving the weight $P(e)P(0)^{m-1}\kappa_{\beta}(e)^{2}$ in Eq. (S63). If $g(e)\neq 0$, this configuration is excluded from Eq. (S64). Such terms occur at every site in $\bigcup_{a}\ell_{a}$, so the replica difference includes contributions from local errors along the entire selected support. The single-flag calculation below determines the local dilute coefficient while retaining the terms needed for the $m\to 1$ limit. Accumulation at fixed nonzero noise strength is established by the subsequent collective bounds, with correlations between different sites included.

### 2.5 A local witness and the dilute coefficient

A lower bound does not require diagonalizing the environment state. It is enough to identify an observable whose mean depends on the logical input. The following witness compares error branches differing by a fixed support; its expectation separates the probability supplied by the noise from the overlap left by finite-strength preparation.

###### Lemma 2.5 (A norm-one witness for leakage).

If $g(u)\neq 0$, define the Hellinger overlap of an error distribution with its translate [29] by

$$H_{P}(u)=\sum_{x}\sqrt{P(x)P(x\oplus u)}.$$

Then

$$\|B\|_{1}\geq H_{P}(u)\kappa_{\beta}(u),\qquad D_{\mathrm{AQEC}}\geq\frac{1}{2}H_{P}(u)^{2}\kappa_{\beta}(u)^{2}.$$

For independent bit flips of probability $p$, $H_{P}(u)=[2\sqrt{p(1-p)}]^{|u|}$.

###### Proof.

On the matrix-label space, the operator defined by $W_{u}(|q\rangle_{R}|x\rangle_{E})=\chi_{q}(u)|q\rangle_{R}|x\oplus u\rangle_{E}$ is unitary and has operator norm one. Since $g(u)\neq 0$, the corresponding entries of $\Lambda$ vanish. Equation (S60) gives

$$\operatorname{Tr}(W_{u}B)=\frac{1}{K}\sum_{q,x}\chi_{q}(u)^{2}\sqrt{P(x)P(x\oplus u)}\kappa_{\beta}(u)=H_{P}(u)\kappa_{\beta}(u).$$

Trace-norm duality [21, Sec. 1.1.3] gives the first bound, and quantum Pinsker with natural logarithms [21, Theorem 5.38] gives $D_{\mathrm{AQEC}}\geq\|B\|_{1}^{2}/2$. For independent noise, the overlap factors over the sites of $u$; sites outside $u$ contribute one. ∎

For a toric edge, Lemmas 2.3 and 2.5 give the direct connection to the complete noise channel:

$$\|B\|_{1}\geq 2\sqrt{p(1-p)}\,\varepsilon_{\rm SV}(\{e\}),\qquad D_{\mathrm{AQEC}}\geq 2p(1-p)\varepsilon_{\rm SV}(\{e\})^{2}.$$

For a general CSS encoding the common lower bounds remain those in terms of $\kappa_{\beta}(e)$; an upper bound on subsystem variance would be needed to replace $\kappa_{\beta}(e)$ by the variance itself in that more general case. For bounded check incidence and uniformly bounded strengths, any site with $g(e)\neq 0$ has a positive, size-independent kernel lower bound. Equations (S48) and (S68) then give positive norm and entropy defects at every fixed $0<p<1$. The norm defect obstructs recovery directly through Lemma 2.9, even when the number of selected logical qubits grows.

An exact environmental calculation makes the dilute expansion transparent. For $g(e)\neq 0$, let $S=g(e)\cdot q$ be the corresponding uniformly random reference parity and retain the environment flag $E_{e}$. This is a partial trace of the environment of the original full noise channel. In the error-flag basis $\{|0\rangle_{E_{e}},|1\rangle_{E_{e}}\}$, the conditional density matrices are

$$\rho_{E_{e}}^{\pm}=\begin{pmatrix}1-p&\pm\sqrt{p(1-p)}\,\kappa_{\beta}(e)\\ \pm\sqrt{p(1-p)}\,\kappa_{\beta}(e)&p\end{pmatrix}.$$

The superscripts $+$ and $-$ correspond to $S=0$ and $S=1$, respectively; the flag basis records absence or presence of the physical flip and is not a logical basis. Tracing all other flags sets their two error indices equal and sums their probabilities to one. The average is $\operatorname{diag}(1-p,p)$. Diagonalizing these two matrices and applying data processing [21, Theorem 5.35] gives

$$D_{\mathrm{AQEC}}\geq I(S:E_{e})=h_{2}(p)-h_{2}\!\left(\frac{1-\sqrt{(1-2p)^{2}+4p(1-p)\kappa_{\beta}(e)^{2}}}{2}\right)\geq 2p(1-p)\kappa_{\beta}(e)^{2},$$

where $h_{2}(z)=-z\log z-(1-z)\log(1-z)$. All entropy bounds refer to the same $D_{\mathrm{AQEC}}$ of the full channel; $I(S:E_{e})$ is only the intermediate mutual information produced by discarding other systems. The final inequality follows from Pinsker applied to each conditional matrix and its average.

This calculation also fixes the local coefficient in a dilute replica expansion. At fixed $0<p<1/2$, expansion in $\kappa_{\beta}(e)$ gives

$$I(S:E_{e})=\frac{p(1-p)}{1-2p}\log\frac{1-p}{p}\,\kappa_{\beta}(e)^{2}+O_{p}(\kappa_{\beta}(e)^{4}).$$

Indeed, the two conditional eigenvalues are $1-p+\frac{p(1-p)}{1-2p}\kappa_{\beta}(e)^{2}+O_{p}(\kappa_{\beta}(e)^{4})$ and $p-\frac{p(1-p)}{1-2p}\kappa_{\beta}(e)^{2}+O_{p}(\kappa_{\beta}(e)^{4})$. The corresponding replica entropy difference is $(m-1)^{-1}\log\{\operatorname{Tr}[(\rho_{E_{e}}^{+})^{m}]/[(1-p)^{m}+p^{m}]\}$. Its coefficient of $\kappa_{\beta}(e)^{2}$ is

$$\frac{mp(1-p)}{(m-1)(1-2p)}\frac{(1-p)^{m-1}-p^{m-1}}{(1-p)^{m}+p^{m}}\xrightarrow[m\to 1]{}\frac{p(1-p)}{1-2p}\log\frac{1-p}{p}.$$

Both $p$ and $p^{m}$ occur before the $m\to 1$ limit. Dropping $p^{m}$ at fixed integer $m>1$ creates a spurious $m/(m-1)$ singularity. Keeping both terms gives the finite coefficient proportional to $p\log(1/p)$. Equivalently, at fixed overlap,

$$\displaystyle I(S:E_{e}) \displaystyle=p\kappa_{\beta}(e)^{2}\log(1/p)$$

$$\displaystyle\quad+p\left\{\kappa_{\beta}(e)^{2}+[1-\kappa_{\beta}(e)^{2}]\log[1-\kappa_{\beta}(e)^{2}]\right\}+O(p^{2}\log(1/p)).$$

We use $0\log 0=0$. At $p=1/2$, the quadratic coefficient in Eq. (S73) is its continuous value $1/2$. A local expansion of this kind identifies the leakage mechanism but cannot be summed over an increasing number of positions without controlling correlations and information saturation. The following collective bounds perform that step nonperturbatively.

### 2.6 Independent parities and collective anchors

There are two ways for local leakage to accumulate. Different locations may reveal independent logical parities, or they may provide repeated evidence about the same parity. The first allows an additive information bound. The second requires a collective witness that retains correlations and respects the finite information available in each logical degree of freedom.

###### Lemma 2.6 (Independent logical parities).

For a physical set $A$, choose $e_{1},\ldots,e_{r}\in A$ whose columns $g(e_{a})$ form a basis of the span of $\{g(e):e\in A\}$. Under independent bit-flip noise,

$$D_{\mathrm{AQEC}}\geq 2p(1-p)\sum_{a=1}^{r}\kappa_{\beta}(e_{a})^{2}.$$

If $k\geq 1$, every physical qubit meets at most $\Delta_{Z}$ measured checks, and $0\leq\beta_{j}\leq\beta_{0}$ for all $j$, choosing $A=[n]$ gives

$$\frac{D_{\mathrm{AQEC}}}{k}\geq 2p(1-p)e^{-2\Delta_{Z}\beta_{0}}.$$

###### Proof.

The bits $S_{a}=g(e_{a})\cdot q$ are independent and uniform because the columns are linearly independent and $q$ is uniform. The mutual-information chain rule, data processing, and nonnegativity of conditional mutual information [21, Ch. 5] give

$$\displaystyle I(R:E) \displaystyle\geq I(S_{1}\cdots S_{r}:E)$$

$$\displaystyle=\sum_{a}\bigl[I(S_{a}:E)+I(S_{a}:S_{1}\cdots S_{a-1}\mid E)\bigr]\geq\sum_{a}I(S_{a}:E_{e_{a}}).$$

Here independence removes $I(S_{a}:S_{1}\cdots S_{a-1})$, and the conditional mutual information is nonnegative. Equation (S72) bounds each term. The environment flags themselves need not be independent.

The physical binary rows $\ell_{a}$ are linearly independent: a relation giving the empty physical support would contradict independence of their logical classes. The full matrix with columns $g(e)$ therefore has rank $k$. For $A=[n]$ one may choose $r=k$, and Eq. (S48) gives $\kappa_{\beta}(e_{a})\geq\exp[-\sum_{j\in\sigma(e_{a})}\beta_{j}]\geq e^{-\Delta_{Z}\beta_{0}}$. The same argument applies to any subset whose incident checks obey the strength bound, as used for the enhanced-footprint converse in Eq. (S176). ∎

###### Lemma 2.7 (Many anchors for one logical parity).

Suppose $M\geq 1$ sites $e_{1},\ldots,e_{M}$ have the same nonzero column $g(e_{i})=g_{0}$, their syndrome supports are pairwise disjoint, and each syndrome contains $s$ checks. Suppose all checks in these syndromes have strength $\beta$; checks elsewhere may have arbitrary nonnegative strengths. Under independent noise with $a=2\sqrt{p(1-p)}$,

$$D_{\mathrm{AQEC}}\geq\frac{a^{2}Me^{-2s\beta}}{2[1+2^{2s}a^{2}Me^{-2s\beta}]}.$$

The constants are independent of system size, logical dimension, and preparation strength.

###### Proof.

Measure Pauli $X$ on the selected environment flags, obtaining $Y_{i}=\pm 1$, and set $S=(-1)^{g_{0}\cdot q}$. Because $g_{0}\neq 0$ and $q$ is uniform, the two signs of $S$ are equally probable. In this proof, $\langle\cdot\rangle$ denotes a classical average over the joint measurement distribution $P(q,Y)=K^{-1}P(Y\mid q)$, while $\langle f(Y)\rangle_{q}=\sum_{Y}P(Y\mid q)f(Y)$ fixes the logical label. For any subset $A$ of the selected physical sites, direct summation of Eq. (S60) yields

$$\left\langle\prod_{e_{i}\in A}Y_{i}\right\rangle_{q}=a^{|A|}\chi_{q}(A)\kappa_{\beta}(A).$$

Each flipped environment index contributes $2\sqrt{p(1-p)}$; every unflipped index contributes one. With $T=\sum_{i}Y_{i}$,

$$\displaystyle\langle ST\rangle \displaystyle=a\sum_{i}\kappa_{\beta}(e_{i})\geq aMe^{-s\beta},$$

$$\displaystyle\langle T^{2}\rangle \displaystyle=M+a^{2}\sum_{i\neq j}\kappa_{\beta}(e_{i}\oplus e_{j})\leq M+a^{2}M(M-1)\operatorname{sech}^{2s}\beta.$$

The pair bound follows from disjoint syndrome supports and Eq. (S48); it does not factor the joint environment state.

The uniform binary prior gives

$$\displaystyle I(S:Y) \displaystyle=\sum_{Y}P(Y)\left[\log 2-h_{2}\!\left(P(S=1\mid Y)\right)\right]$$

$$\displaystyle\geq\frac{1}{2}\sum_{Y}P(Y)[P(S=1\mid Y)-P(S=-1\mid Y)]^{2}$$

$$\displaystyle\geq\frac{\langle ST\rangle^{2}}{2\langle T^{2}\rangle}.$$

The first inequality is the binary Pinsker bound [21, Theorem 5.38]. The second is Cauchy–Schwarz applied to $\langle ST\rangle=\sum_{Y}T(Y)[P(S=1,Y)-P(S=-1,Y)]$. Data processing gives $D_{\mathrm{AQEC}}\geq I(S:Y)$. Substitution of the two moments, followed by $\operatorname{sech}\beta\leq 2e^{-\beta}$ and $M-1\leq M$, proves the bound. ∎

For standard straight toric representatives, distinct collinear edges do not share a plaquette. Thus $M=L$, with $s=2$ in two dimensions and $s=4$ in three dimensions. The same anchors work when all two or three toric logical qubits are selected: the other coordinate-direction representatives do not use these physical edges. At any fixed $0<p<1$, Eq. (S79) shows that $D_{\mathrm{AQEC}}\to 0$ requires respectively

$$\beta-\frac{1}{4}\log L\longrightarrow+\infty\quad(\mathrm{2D}),\qquad\beta-\frac{1}{8}\log L\longrightarrow+\infty\quad(\mathrm{3D}).$$

These are necessary conditions; the coefficients are not asserted to be optimal. The denominator in Eq. (S79) is essential: many anchors observe the same binary variable, whose information cannot grow without bound.

The same argument supplies a necessary strength for local enhancement. If each selected edge lies on the enhanced representative and all checks incident on these edges have strength $\beta_{R}$, then both Eq. (S81) and Eq. (S82) use only $\beta_{R}$. The kernel bounds on these syndromes do not involve checks in the bulk. Taking the same $M=L$ disjoint collinear anchors gives

$$\beta_{R}-\frac{1}{4}\log L\longrightarrow+\infty\quad(\mathrm{2D}),\qquad\beta_{R}-\frac{1}{8}\log L\longrightarrow+\infty\quad(\mathrm{3D})$$

as necessary conditions for vanishing total AQEC entropy, even when the bulk strength is kept fixed. Thus the necessary and sufficient local enhancement strengths agree at logarithmic order; no matching of their leading coefficients is asserted.

A concrete example explains why the collective estimate is necessary. For the two-dimensional code, take $\beta(L)=\frac{1}{4}\log L$. Equation (S54) gives

$$\max_{e}\varepsilon_{\rm SV}(\{e\})=\frac{\operatorname{sech}^{2}\beta(L)}{1+\tanh^{L^{2}}\beta(L)}\sim\frac{4}{\sqrt{L}}\longrightarrow 0.$$

Nevertheless $Le^{-4\beta(L)}=1$, so Eq. (S79) gives

$$D_{\mathrm{AQEC}}\geq\frac{2p(1-p)}{1+64p(1-p)}>0\qquad(0<p<1\text{ fixed}).$$

Thus no size-independent upper bound on the full AQEC entropy can be a function only of single-site subsystem variance that vanishes when that variance vanishes. Many individually weak local signals can leave a finite total correlation with the environment. This example applies also at any sufficiently small fixed noise probability, within the regime where recovery upper bounds are relevant.

###### Lemma 2.8 (Many anchors at arbitrary logical dimension).

The common-column requirement can be removed for a trace-distance bound. For $M\geq 1$ sites satisfying $g(e_{i})\neq 0$, pairwise disjoint syndrome supports, and $|\sigma(e_{i})|\leq\Delta_{Z}$, uniform strength and independent noise give

$$\varepsilon=\frac{1}{2}\|B\|_{1}\geq\frac{a^{2}Me^{-2\Delta_{Z}\beta}}{4[1+2^{2\Delta_{Z}}a^{2}Me^{-2\Delta_{Z}\beta}]},\qquad a=2\sqrt{p(1-p)}.$$

###### Proof.

Let $P(q,Y)$ denote the joint classical distribution obtained by measuring the reference in its classical basis and the chosen environment flags in the $X$ basis. Its product comparator is $Q(q,Y)=K^{-1}P(Y)$, where $P(Y)=\sum_{q}P(q,Y)$. Use the statistic

$$F(q,Y)=\sum_{i}\chi_{q}(e_{i})Y_{i},\qquad b_{i}=e^{-\beta|\sigma(e_{i})|}.$$

We write $\langle F\rangle_{P}=\sum_{q,Y}P(q,Y)F(q,Y)$, and similarly for $F^{2}$ and the distribution $Q$. The first moments and character orthogonality give

$$\langle F\rangle_{P}=a\sum_{i}\kappa_{\beta}(e_{i})\geq a\sum_{i}b_{i},\qquad\langle F\rangle_{Q}=0.$$

For the second moments,

$$\displaystyle\langle F^{2}\rangle_{Q} \displaystyle=M+a^{2}\!\sum_{\begin{subarray}{c}i\neq j\\ g(e_{i})=g(e_{j})\end{subarray}}\kappa_{\beta}(e_{i}\oplus e_{j})$$

$$\displaystyle\leq\langle F^{2}\rangle_{P}=M+a^{2}\sum_{i\neq j}\kappa_{\beta}(e_{i}\oplus e_{j})\leq M+2^{2\Delta_{Z}}a^{2}\left(\sum_{i}b_{i}\right)^{2}.$$

Nonnegativity of the kernel proves the first inequality. Disjoint syndromes and $\operatorname{sech}\beta\leq 2e^{-\beta}$ bound each pair kernel by $2^{2\Delta_{Z}}b_{i}b_{j}$.

For any two distributions and real statistic, Cauchy–Schwarz with weight $|P-Q|$ gives

$$|\langle F\rangle_{P}-\langle F\rangle_{Q}|^{2}\leq 2\operatorname{TV}(P,Q)(\langle F^{2}\rangle_{P}+\langle F^{2}\rangle_{Q}).$$

Here $\operatorname{TV}(P,Q)=\tfrac{1}{2}\sum_{q,Y}|P(q,Y)-Q(q,Y)|$. Trace-distance contractivity under the measurement channel [21, Sec. 3.3] then yields

$$\varepsilon\geq\operatorname{TV}(P,Q)\geq\frac{a^{2}(\sum_{i}b_{i})^{2}}{4[M+2^{2\Delta_{Z}}a^{2}(\sum_{i}b_{i})^{2}]}.$$

The right-hand side increases with $(\sum_{i}b_{i})^{2}$. Substituting $\sum_{i}b_{i}\geq Me^{-\Delta_{Z}\beta}$ proves the claim. ∎

Let $G_{Z}$ join physical qubits sharing a measured check, and suppose its maximum degree is $D$. Set $U=|\bigcup_{a}\ell_{a}|$, as in the main text. The induced graph on the union of selected representatives has an independent set of size at least $U/(D+1)$. Its vertices have disjoint syndrome supports, and all have nonzero logical column. For fixed $0<p<1$ and size-independent bounds $D$ and $\Delta_{Z}>0$, vanishing $\varepsilon$ therefore requires

$$\beta-\frac{\log U}{2\Delta_{Z}}\longrightarrow+\infty.$$

This argument makes no fixed-$k$ assumption. At constant encoding rate, $U\geq k=\Theta(n)$, so the necessary strength is logarithmic in $n$. For general selected encodings, $U$ cannot be replaced by $n$: adding ancillary qubits outside the logical supports does not add vulnerable anchors. This obstruction concerns full-register trace-distance decoupling; it is not a necessary condition for vanishing entropy density alone.

### 2.7 Conversion to recovery and entropy density

Trace-distance decoupling controls recovery of the entire selected register uniformly in its dimension. Conversion to total AQEC entropy depends on that dimension, so total entropy and entropy per logical qubit must be kept distinct when $k$ grows.

###### Lemma 2.9 (Recovery and entropy at arbitrary rate).

Let $F_{e}^{\star}$ be the optimal entanglement fidelity for the maximally mixed input on the entire selected register, with squared fidelity convention. The entropy-density statements assume $k\geq 1$. For an empty register, $K=1$ and $B=D_{\mathrm{AQEC}}=0$, so no density is defined. The fidelity obeys the fixed-input duality in equation S41 and the bounds

$$\frac{\varepsilon^{2}}{4}\leq 1-F_{e}^{\star}\leq 2\varepsilon-\varepsilon^{2}\leq 2\varepsilon.$$

For the classical–quantum reference–environment state of this model,

$$D_{\mathrm{AQEC}}\leq\varepsilon\log K+(1+\varepsilon)h_{2}\!\left(\frac{\varepsilon}{1+\varepsilon}\right).$$

Consequently $\varepsilon\to 0$ is equivalent to $F_{e}^{\star}\to 1$ and implies $D_{\mathrm{AQEC}}/k\to 0$. The stronger condition $k\varepsilon\to 0$ implies $D_{\mathrm{AQEC}}\to 0$. For fixed $k$, vanishing AQEC entropy, vanishing $\varepsilon$, and $F_{e}^{\star}\to 1$ are therefore equivalent.

###### Proof.

First prove equation S41. Fix an environment state $\xi_{E}$ and a purification $|\chi\rangle_{FE}$. Uhlmann’s theorem [30] optimizes the overlap of a purification of $\rho_{RE}$ with $|\Phi_{K}\rangle_{RL}|\chi\rangle_{FE}$ by an isometry from the physical output $Q$ to $LF$, enlarging $F$ when necessary. Regard this isometry as a recovery dilation. The resulting entanglement fidelity, which sums over all states of $FE$, is at least this one squared overlap. Maximizing over $\xi_{E}$ proves the $\geq$ direction. Conversely, for any recovery dilation let $|\Psi\rangle_{RLFE}$ be its pure output and put $|v\rangle_{FE}=(\langle\Phi_{K}|_{RL}\otimes I_{FE})|\Psi\rangle$. Its squared norm is that recovery’s entanglement fidelity. If it is nonzero, normalize $|v\rangle$ to $|\chi\rangle$ and set $\xi_{E}=\operatorname{Tr}_{F}|\chi\rangle\langle\chi|$. The overlap with $|\Phi_{K}\rangle|\chi\rangle$ is then exactly $\|v\|$, so Uhlmann’s theorem bounds this recovery fidelity by the right-hand side of equation S41. A zero fidelity is immediate. Taking the supremum over recoveries proves equality.

For squared fidelity $F(\rho,\sigma)=\|\sqrt{\rho}\sqrt{\sigma}\|_{1}^{2}$, the Fuchs–van de Graaf inequality [29] gives

$$F\!\left(\rho_{RE},\frac{I_{R}}{K}\otimes\rho_{E}\right)\geq(1-\varepsilon)^{2}.$$

Choosing $\xi_{E}=\rho_{E}$ in Eq. (S41) gives $F_{e}^{\star}\geq(1-\varepsilon)^{2}$ and hence the upper infidelity bound.

Conversely, let a recovery have entanglement infidelity $r$. Uhlmann’s theorem applied to its output and the desired maximally entangled state gives some environment state $\xi_{E}$ for which

$$\frac{1}{2}\left\|\rho_{RE}-\frac{I_{R}}{K}\otimes\xi_{E}\right\|_{1}\leq\sqrt{r},\qquad\frac{1}{2}\|\rho_{E}-\xi_{E}\|_{1}\leq\sqrt{r}.$$

The second inequality follows by partial trace. The triangle inequality then gives $\varepsilon\leq 2\sqrt{r}$, proving the lower bound on optimal infidelity.

Finally, both $\rho_{RE}$ and $I_{R}/K\otimes\rho_{E}$ are classical on the same $K$-dimensional reference. The classical–quantum case of Lemma 2 in Ref. [31], with its systems $A=R$ and $B=E$, bounds their conditional-entropy difference by $\varepsilon\log K+(1+\varepsilon)h_{2}(\varepsilon/(1+\varepsilon))$. Using $I(R:E)=\log K-S(R|E)$ gives Eq. (S96). Here the classical reference permits the coefficient $\log K$, rather than the $2\log K$ of the general quantum bound. Since $\log K=k\log 2$, division by $k$ proves the density statement; $k\varepsilon\to 0$ controls the total entropy as well. ∎

These bounds concern entanglement fidelity for the full maximally mixed logical input; the proof does not replace it with a worst-case recovery criterion. Entropy density alone is weaker even than this full-register criterion. For example, complete dephasing of one logical qubit and the identity channel on the other $k-1$ qubits give

$$D_{\mathrm{AQEC}}=\log 2,\qquad\frac{D_{\mathrm{AQEC}}}{k}\longrightarrow 0,\qquad F_{e}^{\star}=\frac{1}{2}.$$

This example explains why the rate-dependent statements retain separate conditions for entropy density, total leakage, and recovery of the entire logical register.

## Supplementary Note 3: Local enhancement: operator estimates and geometry

Local enhancement suppresses the local leakage identified in Supplementary Note 2. Errors with syndrome on an enhanced check have a small residual overlap, while silent errors with nonzero logical parity must grow across the protected neighborhood. We first bound their contributions to the environment state under projective enhancement, and then treat finite measurement strength. The estimates apply to correlated noise; the code geometry enters through the minimum size of a silent component.

All qubit supports are identified with vectors over $\mathbb{F}_{2}$; addition of supports is symmetric difference, denoted by $\oplus$. The probability of the physical $X$-error support $x$ is $P(x)$. We assume local stochasticity [32],

$$\Pr[A\subseteq x]\leq\eta^{|A|}\quad\text{for every fixed qubit set }A,\qquad 0\leq\eta\leq 1.$$

The distribution $P$ may contain correlations. Local stochasticity controls the probability of a prescribed support while allowing arbitrary dependence among errors elsewhere.

Let $G_{Z}$ be the graph whose vertices are physical qubits, with an edge between two distinct qubits whenever they belong to a common measured $Z$ check. We use connectedness and graph distance in this graph. Its degree is bounded uniformly for the code families considered here. Write

$$\sigma(x)=\operatorname{supp}(H_{Z}x),\qquad g(x)=\bigl(|x\cap\ell_{1}|,\ldots,|x\cap\ell_{k}|\bigr)\pmod{2},\qquad\chi_{q}(x)=(-1)^{q\cdot g(x)}.$$

Here $\ell_{1},\ldots,\ell_{k}$ are the selected independent $Z$-logical representatives, $q\in\mathbb{F}_{2}^{k}$, $K=2^{k}$, and $\ell(q)=\bigoplus_{a}q_{a}\ell_{a}$. The protected measured checks form a set $\mathcal{P}_{r}$. A support is *silent in the protected region* when $\sigma(x)\cap\mathcal{P}_{r}=\varnothing$. This condition need not make its syndrome vanish outside that region.

### 3.1 Projection and the exact connected-component expansion

Hard projection isolates the enhancement mechanism in its simplest form: any error with a protected syndrome has zero overlap within the encoded subspace. Decomposing the remaining errors into connected components then separates those that can carry logical information from those that cannot.

###### Lemma 3.1 (Hard projection and logical sectors).

For the finite-strength state $|\psi_{\beta}\rangle$, define

$$\Pi_{r}=\prod_{j\in\mathcal{P}_{r}}\frac{I+B_{j}}{2},\qquad|\psi_{r}\rangle=\frac{\Pi_{r}|\psi_{\beta}\rangle}{\sqrt{\langle\psi_{\beta}|\Pi_{r}|\psi_{\beta}\rangle}},\qquad|q\rangle_{r}=Z^{\ell(q)}|\psi_{r}\rangle.$$

These states are well defined and the states $|q\rangle_{r}$ are orthonormal. With $\kappa_{r}(x)=\langle\psi_{r}|X_{x}|\psi_{r}\rangle$,

$$\displaystyle{}_{r}\langle q|X_{x}|q^{\prime}\rangle_{r} \displaystyle=\delta_{q,q^{\prime}}\chi_{q}(x)\kappa_{r}(x),$$

$$\displaystyle\sigma(x)\cap\mathcal{P}_{r}\neq\varnothing \displaystyle\quad\Longrightarrow\quad\kappa_{r}(x)=0.$$

###### Proof.

All measured checks are positive-phase $Z$ operators. The computational-basis state $|0\rangle^{\otimes n}$ therefore has eigenvalue $+1$ for every $B_{j}$. Its amplitude in the finite-strength state is nonzero, so the denominator in (S102) is strictly positive. On the range of $\Pi_{r}$, each protected filter $\exp(\beta_{j}B_{j}/2)$ acts as the scalar $\exp(\beta_{j}/2)$. Consequently $|\psi_{r}\rangle$ depends only on the exterior measurement strengths and the protected projectors, not on the finite strengths used on protected checks before projection.

Choose logical $X$ operators dual to the selected $Z$ representatives. They commute with every $Z$-check filter and with $\Pi_{r}$, and they stabilize the initial state $|+\rangle^{\otimes n}$. Their eigenvalues on $|q\rangle_{r}$ are $(-1)^{q_{a}}$. Distinct logical labels thus lie in orthogonal joint eigenspaces. Every physical $X_{x}$ commutes with these logical $X$ operators, so its matrix elements between distinct $q$ sectors vanish. For the diagonal matrix element, commute $X_{x}$ through $Z^{\ell(q)}$ to obtain the sign $\chi_{q}(x)$ in (S103).

The same argument covers a selected subset of all logical qubits. The unnormalized filtered states belonging to its basis labels have the same norm, because $Z^{\ell(q)}$ is unitary and commutes with the filter and projector. Their orthogonality then makes the branch success probability independent of an arbitrary logical superposition. Hence the normalized encoding is an isometry, rather than an input-dependent postselection map.

Finally, if $j\in\sigma(x)\cap\mathcal{P}_{r}$, then $B_{j}$ anticommutes with $X_{x}$, and

$$(I+B_{j})X_{x}(I+B_{j})=0.$$

All protected projectors commute. Their product therefore satisfies $\Pi_{r}X_{x}\Pi_{r}=0$, which proves (S104). ∎

###### Lemma 3.2 (Syndrome separation of connected components).

If $x=\bigsqcup_{i}\Gamma_{i}$ is its connected-component decomposition in $G_{Z}$, then

$$\sigma(x)=\bigsqcup_{i}\sigma(\Gamma_{i}),\qquad\chi_{q}(x)=\prod_{i}\chi_{q}(\Gamma_{i}).$$

Thus a protected-syndrome-silent error has only silent components. If it distinguishes $q$ from $q^{\prime}$, an odd number of its components distinguish that same pair.

###### Proof.

A measured check cannot touch two distinct components: a qubit of one and a qubit of the other would then be adjacent in $G_{Z}$. The sets of checks touched by distinct components are consequently disjoint, so their syndromes cannot cancel each other. This proves the first identity. Intersection parity adds on disjoint supports, proving the second. In particular, $\chi_{q}(x)\chi_{q^{\prime}}(x)$ is the product of a factor $-1$ for each component that distinguishes the two labels and a factor $+1$ for each other component. ∎

For a logical pair $q,q^{\prime}$, define

$$\displaystyle\mathcal{C}(q,q^{\prime}) \displaystyle=\{\Gamma:\ \Gamma\text{ is connected in }G_{Z},\ \chi_{q}(\Gamma)\neq\chi_{q^{\prime}}(\Gamma)\},$$

$$\displaystyle\mathcal{C}_{r}(q,q^{\prime}) \displaystyle=\{\Gamma\in\mathcal{C}(q,q^{\prime}):\sigma(\Gamma)\cap\mathcal{P}_{r}=\varnothing\}.$$

A family of connected supports is *compatible* if its members are pairwise disjoint and no edge of $G_{Z}$ joins distinct members. This is precisely the condition for its members to occur as complete connected components of one error difference. We write $\mathrm{Comp}(x)$ for the set of connected components of $x$.

###### Lemma 3.3 (Parity-family identity).

Define the pairwise environment matrix

$$(D_{r}^{q,q^{\prime}})_{uv}=\sqrt{P(u)P(v)}[\chi_{q}(u\oplus v)-\chi_{q^{\prime}}(u\oplus v)]\kappa_{r}(u\oplus v).$$

For each compatible, nonempty family $F\subseteq\mathcal{C}_{r}(q,q^{\prime})$, define

$$(D_{r,F}^{q,q^{\prime}})_{uv}=(-2)^{|F|}\sqrt{P(u)P(v)}\,\chi_{q^{\prime}}(u\oplus v)\kappa_{r}(u\oplus v)\mathbf{1}\{F\subseteq\mathrm{Comp}(u\oplus v)\}.$$

Then the following is an exact matrix identity:

$$D_{r}^{q,q^{\prime}}=\sum_{\begin{subarray}{c}\varnothing\neq F\subseteq\mathcal{C}_{r}(q,q^{\prime})\\ F\text{ compatible}\end{subarray}}D_{r,F}^{q,q^{\prime}}.$$

###### Proof.

For a fixed error difference $x$, let $A(x)$ be the components of $x$ that distinguish $q$ from $q^{\prime}$. By character multiplication,

$$\displaystyle\chi_{q}(x)-\chi_{q^{\prime}}(x) \displaystyle=\chi_{q^{\prime}}(x)\left[\prod_{\Gamma\in A(x)}(1-2)-1\right]$$

$$\displaystyle=\chi_{q^{\prime}}(x)\sum_{\varnothing\neq F\subseteq A(x)}(-2)^{|F|}.$$

When $\kappa_{r}(x)\neq 0$, Lemmas 3.1 and 3.2 imply that all components of $x$ are silent in $\mathcal{P}_{r}$. Every member of $A(x)$ then belongs to $\mathcal{C}_{r}(q,q^{\prime})$. Actual components are compatible, and the indicator in (S110) selects exactly the nonempty subsets of $A(x)$. Multiplying (S113) by $\sqrt{P(u)P(v)}\kappa_{r}(x)$ with $x=u\oplus v$ proves the claimed identity entry by entry. If $\kappa_{r}(x)=0$, both sides vanish. The signed inclusion–exclusion coefficients are retained throughout this step. ∎

### 3.2 A trace-norm estimate for each family

For each family, a cross-Gram representation bounds the trace norm after summing over all exterior errors. Local stochasticity then controls the probability of the prescribed support, without conditioning the noise on the exterior configuration.

###### Lemma 3.4 (Cross-Gram estimate).

Every compatible, nonempty family satisfies

$$\|D_{r,F}^{q,q^{\prime}}\|_{1}\leq\prod_{\Gamma\in F}(C_{0}\sqrt{\eta})^{|\Gamma|},\qquad C_{0}=4.$$

The constant is independent of system size and logical dimension.

###### Proof.

For $\eta=0$, (S100) implies that the empty error has probability one, and the claim is immediate. Assume $\eta>0$. Put $S=\bigcup_{\Gamma\in F}\Gamma$ and define its external vertex boundary by

$$\partial_{G}S=\{e\notin S:\ e\text{ has a neighbor in }S\}.$$

Compatibility gives the exact equivalence

$$F\subseteq\mathrm{Comp}(u\oplus v)\quad\Longleftrightarrow\quad(u\oplus v)|_{S}=\mathbf{1},\qquad(u\oplus v)|_{\partial_{G}S}=0.$$

No condition is imposed outside $S\cup\partial_{G}S$.

Partition the permitted matrix entries into assignments

$$u|_{S}=z,\quad v|_{S}=\mathbf{1}-z,\qquad u|_{\partial_{G}S}=v|_{\partial_{G}S}=w.$$

For fixed $z,w$, denote the allowed row labels by $\mathcal{U}_{z,w}$ and column labels by $\mathcal{V}_{z,w}$. The character $\chi_{q^{\prime}}(u\oplus v)=\chi_{q^{\prime}}(u)\chi_{q^{\prime}}(v)$ merely multiplies rows and columns by signs and therefore does not change singular values. After removing these signs, the submatrix is $(-2)^{|F|}A^{\dagger}C$, where

$$A=\sum_{u\in\mathcal{U}_{z,w}}\sqrt{P(u)}|X_{u}\psi_{r}\rangle\langle u|,\qquad C=\sum_{v\in\mathcal{V}_{z,w}}\sqrt{P(v)}|X_{v}\psi_{r}\rangle\langle v|.$$

Indeed, $\kappa_{r}(u\oplus v)=\langle X_{u}\psi_{r}|X_{v}\psi_{r}\rangle$. The vectors in these operators have unit norm, giving $\|A\|_{2}^{2}=\Pr[x\in\mathcal{U}_{z,w}]$ and $\|C\|_{2}^{2}=\Pr[x\in\mathcal{V}_{z,w}]$. Schatten Hölder [21, Sec. 1.1.3] thus yields

$$\|(-2)^{|F|}A^{\dagger}C\|_{1}\leq 2^{|F|}\sqrt{\Pr[x\in\mathcal{U}_{z,w}]\Pr[x\in\mathcal{V}_{z,w}]}.$$

These probabilities already include the sum over every exterior error configuration.

Sum the boundary assignments before applying local stochasticity. For fixed $z$, Cauchy–Schwarz gives

$$\displaystyle\sum_{w}\sqrt{\Pr[x\in\mathcal{U}_{z,w}]\Pr[x\in\mathcal{V}_{z,w}]}$$

$$\displaystyle\qquad\leq\sqrt{\Pr[x|_{S}=z]\Pr[x|_{S}=\mathbf{1}-z]}\leq\sqrt{\eta^{|z|}\eta^{|S|-|z|}}=\eta^{|S|/2}.$$

Here the event $x|_{S}=z$ requires occupation of the $|z|$ specified sites, so (S100) bounds its probability by $\eta^{|z|}$; requiring additional unoccupied sites can only reduce that probability. The complementary assignment is treated in the same way. This argument neither conditions on the boundary nor assumes that boundary and interior errors are independent.

Use the triangle inequality to sum the assignment submatrices, sum all $2^{|S|}$ choices of $z$, and use $|F|\leq|S|$:

$$\|D_{r,F}^{q,q^{\prime}}\|_{1}\leq 2^{|F|+|S|}\eta^{|S|/2}\leq(4\sqrt{\eta})^{|S|}.$$

The supports in $F$ are disjoint, so $|S|=\sum_{\Gamma\in F}|\Gamma|$, which proves (S114). Summing $w$ by (S120) is also why no factor exponential in the boundary size is necessary. ∎

###### Lemma 3.5 (Summing the families).

Set

$$\Delta_{r}(q,q^{\prime})=\sum_{\Gamma\in\mathcal{C}_{r}(q,q^{\prime})}(C_{0}\sqrt{\eta})^{|\Gamma|}.$$

Then

$$\|D_{r}^{q,q^{\prime}}\|_{1}\leq e^{\Delta_{r}(q,q^{\prime})}-1,\qquad\frac{1}{2}\|B_{r}\|_{1}\leq\frac{1}{2K^{2}}\sum_{q,q^{\prime}}\bigl[e^{\Delta_{r}(q,q^{\prime})}-1\bigr].$$

Here $B_{r}$ is the normalized AQEC matrix deviation for the hard-enhanced encoding and noise distribution $P$.

###### Proof.

Apply the triangle inequality to the exact operator decomposition (S111) and then use Lemma 3.4:

$$\displaystyle\|D_{r}^{q,q^{\prime}}\|_{1} \displaystyle\leq\sum_{\begin{subarray}{c}\varnothing\neq F\subseteq\mathcal{C}_{r}(q,q^{\prime})\\ F\text{ compatible}\end{subarray}}\prod_{\Gamma\in F}(C_{0}\sqrt{\eta})^{|\Gamma|}$$

$$\displaystyle\leq\prod_{\Gamma\in\mathcal{C}_{r}(q,q^{\prime})}\left[1+(C_{0}\sqrt{\eta})^{|\Gamma|}\right]-1\leq e^{\Delta_{r}(q,q^{\prime})}-1.$$

Compatibility is dropped only in the second line, after the contribution of each compatible family has been bounded in trace norm. The final inequality is $1+t\leq e^{t}$ for $t\geq 0$.

For completeness, let $\rho_{E}^{q}$ be the conditional environment state at logical label $q$. Equation (S103) makes the reference–environment state block diagonal in $q$, with conditional matrices

$$(\rho_{E}^{q})_{uv}=\sqrt{P(u)P(v)}\,\chi_{q}(u\oplus v)\kappa_{r}(u\oplus v).$$

Thus $D_{r}^{q,q^{\prime}}=\rho_{E}^{q}-\rho_{E}^{q^{\prime}}$. Since $\rho_{E}=K^{-1}\sum_{q^{\prime}}\rho_{E}^{q^{\prime}}$, the deviation from the product of the marginals is

$$B_{r}=\bigoplus_{q}\frac{1}{K}(\rho_{E}^{q}-\rho_{E})=\bigoplus_{q}\frac{1}{K^{2}}\sum_{q^{\prime}}D_{r}^{q,q^{\prime}}.$$

The full-transpose convention for the AQEC matrices leaves all trace norms unchanged; here the conditional matrices are also real symmetric. Trace-norm additivity over the logical blocks, followed by the triangle inequality within each block, proves the second bound in (S123). It involves an average over pairs of logical labels, not a multiplicative penalty growing with $K$. ∎

For the geometric estimates, write the actual union of selected representatives and its size as

$$R=\bigcup_{a=1}^{k}\ell_{a},\qquad U=|R|.$$

Suppose at most $\mu^{m}$ connected qubit sets of size $m$ contain a fixed qubit, uniformly in system size. Such an exponential bound follows from bounded degree [32], with a constant $\mu$ chosen for the family. Set

$$\lambda=\mu C_{0}\sqrt{\eta}<1.$$

The operator estimates themselves do not require $\lambda<1$; this restriction makes the subsequent sum over connected supports converge uniformly.

Every component distinguishing $q$ from $q^{\prime}$ intersects $\ell(q\oplus q^{\prime})\subseteq R$. If every such protected-silent component has size at least $M(r)$, anchoring it at a qubit of $R$ therefore gives

$$\Delta_{r}(q,q^{\prime})\leq U\sum_{m\geq M(r)}\lambda^{m}\leq\frac{U}{1-\lambda}\lambda^{M(r)}.$$

The sum runs over positive integers and is empty when $M(r)=\infty$. Substituting into (S123) gives the projective part of the main-text enhancement theorem.

### 3.3 Finite measurement strength and the residual kernel

Finite enhancement replaces exact cancellation by a small residual overlap. The same component expansion applies because the residual kernel admits a Gram representation. Each protected syndrome check contributes a suppression factor to the family bound.

Let every strength obey $0\leq\beta_{j}<\infty$, with $\beta_{j}\geq\beta_{R}\geq 0$ on $\mathcal{P}_{r}$.

###### Lemma 3.6 (Residual kernel and finite-strength bound).

Define $D_{\beta}^{q,q^{\prime}}$ and $D_{\beta,F}^{q,q^{\prime}}$ by (S109) and (S110), replacing $\kappa_{r}$ by $\kappa_{\beta}$ and allowing compatible nonempty $F\subseteq\mathcal{C}(q,q^{\prime})$. Then

$$\|D_{\beta,F}^{q,q^{\prime}}\|_{1}\leq\prod_{\Gamma\in F}\left[(C_{0}\sqrt{\eta})^{|\Gamma|}(\operatorname{sech}\beta_{R})^{|\sigma(\Gamma)\cap\mathcal{P}_{r}|}\right].$$

Suppose every silent distinguishing component has size at least $M(r)>0$. If no such component exists, take $M(r)=\infty$ and $\lambda^{M(r)}=0$. Then

$$\displaystyle\Delta_{r,\beta_{R}}(q,q^{\prime}) \displaystyle:=\sum_{\Gamma\in\mathcal{C}(q,q^{\prime})}(C_{0}\sqrt{\eta})^{|\Gamma|}(\operatorname{sech}\beta_{R})^{|\sigma(\Gamma)\cap\mathcal{P}_{r}|}$$

$$\displaystyle\leq\frac{U}{1-\lambda}\left[\lambda\operatorname{sech}\beta_{R}+\lambda^{M(r)}\right].$$

The bounds in (S123) hold for the finite-strength state with $\Delta_{r}$ replaced by $\Delta_{r,\beta_{R}}$.

###### Proof.

The parity expansion (S113) holds without projection. It gives the exact family identity over all of $\mathcal{C}(q,q^{\prime})$. It remains to justify the factors involving $\operatorname{sech}\beta_{R}$ in the operator norm bound, rather than infer them from an elementwise estimate.

Fix a compatible family $F$, and write

$$S=\bigcup_{\Gamma\in F}\Gamma,\qquad J=\bigsqcup_{\Gamma\in F}\sigma(\Gamma).$$

Lemma 3.2 makes the syndrome union disjoint. Fix local assignments on $S\cup\partial_{G}S$ as in (S117). Remove those assignments from $u$ and $v$, leaving supports $\bar{u},\bar{v}$ outside $S\cup\partial_{G}S$. No remaining qubit shares a check with $S$. Moreover the prescribed boundary assignments cancel in $u\oplus v$. Consequently

$$\sigma(u\oplus v)=J\sqcup T,\qquad T=\sigma(\bar{u}\oplus\bar{v}),\qquad T\cap J=\varnothing.$$

In fact each of $\sigma(\bar{u})$ and $\sigma(\bar{v})$ separately avoids all checks touching $S$.

The finite-strength-state overlap depends only on the syndrome. Let $k_{\beta}(s)$ denote its expression for a check subset $s$, so $\kappa_{\beta}(x)=k_{\beta}(\sigma(x))$ for physical supports $x$. Put $u_{j}=\tanh\beta_{j}$ and $\mathcal{R}_{Z}=\ker H_{Z}^{\mathsf{T}}$. The redundancy expansion gives

$$k_{\beta}(s)=\left(\prod_{j\in s}\operatorname{sech}\beta_{j}\right)\frac{\displaystyle\sum_{\begin{subarray}{c}a\in\mathcal{R}_{Z}\\ \operatorname{supp}(a)\cap s=\varnothing\end{subarray}}\prod_{j}u_{j}^{a_{j}}}{\displaystyle\sum_{a\in\mathcal{R}_{Z}}\prod_{j}u_{j}^{a_{j}}}.$$

Commuting $X_{x}$ between the two amplitude filters gives this formula. A check in $\sigma(x)$ cancels out of their combined exponent, whereas every other check retains its full coefficient $\beta_{j}$. Expanding $e^{\beta_{j}B_{j}}=\cosh\beta_{j}(I+u_{j}B_{j})$ against $|+\rangle^{\otimes n}$ retains only products with $H_{Z}^{\mathsf{T}}a=0$. Dividing by the normalization gives (S134). Both sums are positive because they contain the empty redundancy, including when some $u_{j}$ vanish.

For fixed $J$, define on all check subsets outside $J$

$$\displaystyle f_{J}(T) \displaystyle:=\frac{k_{\beta}(J\sqcup T)}{k_{\beta}(J)}$$

$$\displaystyle=\left(\prod_{j\in T}\operatorname{sech}\beta_{j}\right)\frac{\displaystyle\sum_{\begin{subarray}{c}a\in\mathcal{R}_{Z}\\ \operatorname{supp}(a)\cap J=\varnothing\end{subarray}}\left(\prod_{j}u_{j}^{a_{j}}\right)\mathbf{1}\{\operatorname{supp}(a)\cap T=\varnothing\}}{\displaystyle\sum_{\begin{subarray}{c}a\in\mathcal{R}_{Z}\\ \operatorname{supp}(a)\cap J=\varnothing\end{subarray}}\prod_{j}u_{j}^{a_{j}}}.$$

This defines an extension to the full Boolean group of those check subsets, even if some subsets are not attainable physical syndromes. The function has nonnegative Fourier coefficients on that group. Indeed, for $b\in\{0,1\}$ and $c=\operatorname{sech}\beta_{j}\in(0,1]$,

$$c^{b}=\frac{1+c}{2}+\frac{1-c}{2}(-1)^{b},\qquad\mathbf{1}\{\operatorname{supp}(a)\cap T=\varnothing\}=\prod_{j\in\operatorname{supp}(a)}\frac{1+(-1)^{\mathbf{1}\{j\in T\}}}{2}.$$

Every displayed coefficient is nonnegative. Products correspond to convolution of Fourier coefficients, and the weights $\prod_{j}u_{j}^{a_{j}}$ in (S135) are nonnegative. Products and weighted sums thus preserve nonnegativity. After division by the positive denominator, write

$$f_{J}(T)=\sum_{b}c_{b}(-1)^{b\cdot T},\qquad c_{b}\geq 0,\qquad\sum_{b}c_{b}=f_{J}(\varnothing)=1.$$

The index $b$ runs over binary strings on the measured checks outside $J$. The vectors with components $\sqrt{c_{b}}(-1)^{b\cdot s}$ have unit norm and inner product $f_{J}(s\oplus s^{\prime})$. Use the vectors indexed by $s=\sigma(\bar{u})$ and $s^{\prime}=\sigma(\bar{v})$ in place of $|X_{u}\psi_{r}\rangle$ and $|X_{v}\psi_{r}\rangle$ in (S118). This expresses each residual assignment submatrix as a cross-Gram matrix of unit vectors. The same Schatten estimate and boundary sum apply, with the single additional scalar $k_{\beta}(J)$. From (S134),

$$0<k_{\beta}(J)\leq\prod_{j\in J}\operatorname{sech}\beta_{j}\leq(\operatorname{sech}\beta_{R})^{|J\cap\mathcal{P}_{r}|}.$$

The numerator in the redundancy ratio is a sub-sum of the denominator. Disjointness of the syndromes in (S132) makes $|J\cap\mathcal{P}_{r}|=\sum_{\Gamma\in F}|\sigma(\Gamma)\cap\mathcal{P}_{r}|$. Together with (S121), this proves (S130).

For the geometric sum, each distinguishing component intersects $\ell(q\oplus q^{\prime})\subseteq R$, and therefore has an anchor in the actual union $R$. There are at most $U\mu^{m}$ such connected supports of size $m$. If $m<M(r)$, the component cannot be silent, so its weight contains at least one $\operatorname{sech}\beta_{R}$ factor. For $m\geq M(r)$ we simply bound all such factors by one. Hence

$$\displaystyle\Delta_{r,\beta_{R}}(q,q^{\prime}) \displaystyle\leq U\left[\operatorname{sech}\beta_{R}\sum_{1\leq m<M(r)}\lambda^{m}+\sum_{m\geq M(r)}\lambda^{m}\right]$$

$$\displaystyle\leq\frac{U}{1-\lambda}[\lambda\operatorname{sech}\beta_{R}+\lambda^{M(r)}].$$

Both sums run over positive integers. If $M(r)$ is not an integer, the second sum starts at $\lceil M(r)\rceil$, and $\lambda^{\lceil M(r)\rceil}\leq\lambda^{M(r)}$. The same family resummation and logical-block average as in Lemma 3.5 finish the proof. ∎

The two terms in (S131) express different mechanisms. Increasing $\beta_{R}$ suppresses crossings that leave a protected syndrome. Increasing $r$ raises the minimum size of a silent crossing in the geometries below, reducing its contribution through the probability of its support.

### 3.4 The minimum size of a silent component

The operator estimate is common to all the code families considered here. Their differences enter through geometry: a silent component that changes a logical parity must cross enough parallel representatives, or satisfy enough successive syndrome constraints, to acquire a large support.

###### Lemma 3.7 (Toric-code tube geometry).

Choose a fixed number of straight, minimum-weight $Z$-logical strings in the two- or three-dimensional edge-qubit toric code of linear size $L$. Let $r$ be a positive integer, set $r_{0}=\lfloor r/2\rfloor$, and assume $2r_{0}+1\leq L$. Around each chosen string include parallel translates with displacement at most $r_{0}$ in each transverse coordinate, and protect all plaquette ribbons joining neighboring translates in this array. Every protected-syndrome-silent distinguishing component satisfies

$$\displaystyle|\Gamma| \displaystyle\geq 2r_{0}+1\geq r \displaystyle\text{in two dimensions},$$

$$\displaystyle|\Gamma| \displaystyle\geq(2r_{0}+1)^{2}\geq r^{2} \displaystyle\text{in three dimensions}.$$

The protected ribbons lie in a check tube of radius $O(r)$ around each selected string. Protecting further checks in that tube preserves both bounds.

###### Proof.

A distinguishing component has odd intersection with at least one selected string. Indeed, $\chi_{q}(\Gamma)\neq\chi_{q^{\prime}}(\Gamma)$ requires a nonzero parity among the selected representatives. Fix one such string.

In two dimensions, label its parallel translates by $\ell_{y}$, $-r_{0}\leq y\leq r_{0}$. Let $A_{y}$ be the plaquette ribbon joining neighboring translates. The stabilizer relation $\ell_{y}\oplus\ell_{y+1}=H_{Z}^{\mathsf{T}}\mathbf{1}_{A_{y}}$ implies

$$|\Gamma\cap\ell_{y}|+|\Gamma\cap\ell_{y+1}|=|\sigma(\Gamma)\cap A_{y}|=0\pmod{2}.$$

The last equality holds because every plaquette in the ribbon is protected. Odd intersection with the central string therefore propagates to every one of its $2r_{0}+1$ translates. They are edge-disjoint, so $\Gamma$ must contain at least one qubit on each, proving (S140).

In three dimensions label the parallel translates by $\ell_{y,z}$ with $-r_{0}\leq y,z\leq r_{0}$. Apply the same parity relation to the protected ribbons in each transverse direction. The transverse square is connected by these neighboring relations, so odd intersection propagates throughout its $(2r_{0}+1)^{2}$ edge-disjoint strings. This proves (S141). The transverse square has $\ell_{\infty}$ radius $r_{0}$ and transverse graph distance at most $2r_{0}\leq r$ from its center; the ribbons therefore lie in a tube of radius $O(r)$. The condition $2r_{0}+1\leq L$ ensures that the listed translates are distinct on the torus. If tubes around different selected strings overlap, the argument is unchanged: all ribbons used for the chosen central string remain protected. ∎

For a fixed number of straight representatives, $U\leq CL$ for a constant $C$. Using the minimum sizes in Lemma 3.7 and counting through anchors therefore yields, uniformly in the logical pair,

$$\Delta_{r}^{\mathrm{2D}}(q,q^{\prime})\leq\frac{CL}{1-\lambda}\lambda^{2r_{0}+1},\qquad\Delta_{r}^{\mathrm{3D}}(q,q^{\prime})\leq\frac{CL}{1-\lambda}\lambda^{(2r_{0}+1)^{2}}.$$

For finite-strength enhancement, substitute these same minimum sizes into (S131). The separate Wilson-restoration conditions are proved in Supplementary Note 4.

For more general CSS codes, a confinement inequality can replace the ribbon construction. The linear syndrome bound is the robustness property used in quantum expander decoding [33, 32]. Confinement entered single-shot correction through subsystem codes [34]; good linear confinement was subsequently shown to suffice under local stochastic noise [35]. It also enters dimension-jump state preparation [36] and passive quantum memory at nonzero temperature [37]. Its classical counterpart has been used to establish eigenstate localization in quantum-perturbed code Hamiltonians [38]. Here we use the inequality to bound the growth of an error that remains silent throughout the enhanced region. The cutoff in the following definition specifies the range of error weights to which the argument applies.

###### Definition 1 (Linear confinement in the $X$-error sector).

Let $A_{\mu}=X^{a_{\mu}}$ be the $X$ checks and $S_{X}=\operatorname{span}_{\mathbb{F}_{2}}\{a_{\mu}\}$ their support space. For an error $X_{e}$, its measured syndrome is the set $\sigma(e)=\operatorname{supp}(H_{Z}e)$, and its reduced weight is

$$|e|_{\mathrm{red}}=\min_{s\in S_{X}}|e\oplus s|.$$

The code has linear confinement up to cutoff $T>0$ if

$$|\sigma(e)|\geq\kappa|e|_{\mathrm{red}}\qquad\text{whenever }|e|_{\mathrm{red}}<T,$$

for some $\kappa>0$. A family of $n$-qubit codes has *good linear confinement* in this sector if the inequality holds with $\kappa\geq\kappa_{0}>0$ and $T\geq c_{T}n^{\alpha}$, where $\kappa_{0},c_{T},\alpha>0$ are independent of $n$ [35, 36].

Reduced weight here is taken only modulo stabilizers, preserving logical parity as well as syndrome. Errors with the same syndrome but different logical actions are not identified. The adjective “good” specifies the uniform polynomial cutoff; it imposes no code-rate assumption. We require confinement only for $X$ errors detected by the measured $Z$ checks. The constant $\kappa$ is distinct from the preparation overlap $\kappa_{\beta}(x)$.

###### Lemma 3.8 (Growth of a silent core under confinement).

Assume Eq. (S145) with constants $\kappa>0$ and $T>0$. Let $N_{t}(R)$ be the radius-$t$ qubit neighborhood of the actual union $R$ in $G_{Z}$, let $r\geq 1$ be an integer, and assume $\mathcal{P}_{r}$ contains every measured check touching $N_{r-1}(R)$. If each qubit touches at most $\Delta_{Z}>0$ measured checks, then every protected-syndrome-silent error with $g(e)\neq 0$ satisfies

$$|e|\geq\min\left\{T,\left(1+\frac{\kappa}{\Delta_{Z}}\right)^{r}\right\}.$$

In particular the right-hand side is a valid choice of the minimum-size lower bound $M(r)$ in Lemma 3.6.

###### Proof.

Every subset of a minimum-weight representative modulo $S_{X}$ is itself minimum weight in its stabilizer coset. Indeed, let $a\subseteq e$ with $e$ minimum weight modulo $S_{X}$. If some $s\in S_{X}$ reduced the weight of $a$, then

$$|a\oplus s|<|a|\quad\Longleftrightarrow\quad|a\cap s|>\frac{|s|}{2}.$$

It would follow that $|e\cap s|>|s|/2$ and hence $|e\oplus s|<|e|$, a contradiction.

If $|e|\geq T$, (S146) is immediate. Otherwise choose a minimum-weight representative $e_{\min}=e\oplus s$ modulo $S_{X}$, so $|e_{\min}|\leq|e|<T$. Multiplication by an $X$ stabilizer changes neither the $Z$ syndrome nor intersection parity with any selected $Z$ logical: $H_{Z}s=0$ by the CSS commutation relation, and $s\cdot\ell_{a}=0$ because $\ell_{a}$ commutes with every $X$ stabilizer. Thus $e_{\min}$ is still silent in $\mathcal{P}_{r}$ and has $g(e_{\min})\neq 0$.

By Lemma 3.2, each component of $e_{\min}$ is silent in $\mathcal{P}_{r}$, and at least one component $\Gamma$ has $g(\Gamma)\neq 0$. Being a subset of the reduced support $e_{\min}$, $\Gamma$ and each of its subsets are reduced. In particular, $|\Gamma|<T$. Set

$$\Gamma_{t}=\Gamma\cap N_{t}(R),\qquad 0\leq t\leq r.$$

Nonzero logical parity forces $\Gamma$ to intersect $R$, so $|\Gamma_{0}|\geq 1$. For $0\leq t\leq r-1$, reducedness and the cutoff allow (S145) to be applied to $\Gamma_{t}$:

$$|\sigma(\Gamma_{t})|\geq\kappa|\Gamma_{t}|.$$

Every check in this syndrome touches $N_{t}(R)\subseteq N_{r-1}(R)$ and is therefore protected. The full $\Gamma$ is silent on that check, whereas $\Gamma_{t}$ has odd overlap with it. The check must consequently also touch a qubit of $\Gamma\setminus\Gamma_{t}$ to cancel that parity. It shares the check with a qubit of $\Gamma_{t}$, so common-check adjacency places the added qubit in $\Gamma_{t+1}\setminus\Gamma_{t}$.

Each added qubit can account for at most $\Delta_{Z}$ such checks. Counting check–qubit incidences gives

$$\Delta_{Z}|\Gamma_{t+1}\setminus\Gamma_{t}|\geq|\sigma(\Gamma_{t})|\geq\kappa|\Gamma_{t}|,\qquad|\Gamma_{t+1}|\geq\left(1+\frac{\kappa}{\Delta_{Z}}\right)|\Gamma_{t}|.$$

Iterating $r$ times and using $|\Gamma_{0}|\geq 1$ yields

$$|e|\geq|e_{\min}|\geq|\Gamma_{r}|\geq\left(1+\frac{\kappa}{\Delta_{Z}}\right)^{r}.$$

This proves the claim in the case $|e|<T$, and together with the first case proves (S146). Reducing the full error before choosing its component is essential: the confinement hypothesis controls reduced weight, whereas the connected-family sum ranges over arbitrary physical supports. ∎

Combining the appropriate minimum-size bound with Lemma 3.6 gives the width and measurement-strength conditions used in the main text. For uniform asymptotic claims, the graph-counting constant, confinement constant, check incidence, and cutoff must be controlled at the stated scales. Growth in (S146) is guaranteed only up to the cutoff $T$. Throughout, the anchor factor is the actual union size $U=|\bigcup_{a}\ell_{a}|$; it should not be replaced by the size of a single representative when the selected logical register grows.

### 3.5 A soft–hard comparison for finite-strength CSS filters

A second route to finite-strength recovery compares the prepared state directly with its projection onto the protected sector. This separates the quality of that projection from the geometric recovery argument. The comparison uses nonnegative couplings and unsigned $Z$ checks, and remains valid when the protected checks are dependent.

###### Lemma 3.9 (Protected-sector probability and AQEC comparison).

Consider the normalized CSS-filter state

$$|\psi_{\mathrm{soft}}\rangle\propto\exp\!\left(\frac{1}{2}\sum_{j}\beta_{j}B_{j}\right)|+\rangle^{\otimes n},\qquad B_{j}=Z^{h_{j}},\quad\beta_{j}\geq 0.$$

Let $\mathcal{P}_{r}$ be a set of checks with $\beta_{j}\geq\beta_{R}$, and set $\Pi_{r}=\prod_{j\in\mathcal{P}_{r}}(I+B_{j})/2$. The probability of a violation of at least one protected check satisfies

$$q_{r}:=1-\langle\psi_{\mathrm{soft}}|\Pi_{r}|\psi_{\mathrm{soft}}\rangle\leq\sum_{j\in\mathcal{P}_{r}}\frac{1}{1+e^{2\beta_{j}}}\leq|\mathcal{P}_{r}|e^{-2\beta_{R}}.$$

Define $|\psi_{\mathrm{hard}}\rangle=\Pi_{r}|\psi_{\mathrm{soft}}\rangle/\sqrt{1-q_{r}}$. Construct the soft and hard logical bases from the same selected $Z$ representatives, under the logical orthonormality assumptions of the encoding construction, and apply the same physical noise channel. Then their reference–environment states obey

$$\frac{1}{2}\|\rho_{RE}^{\mathrm{soft}}-\rho_{RE}^{\mathrm{hard}}\|_{1}\leq\sqrt{q_{r}},\qquad\varepsilon_{\mathrm{soft}}\leq\varepsilon_{\mathrm{hard}}+2\sqrt{q_{r}},$$

where $\varepsilon=\frac{1}{2}\|\rho_{RE}-(I_{R}/K)\otimes\rho_{E}\|_{1}$ is the normalized AQEC trace-distance deviation and $K$ is the logical dimension.

###### Proof.

Remove only the coupling $\beta_{j}$, and let $m_{j}=\langle B_{j}\rangle_{\beta_{j}=0}$ in the resulting Born measure. Its high-temperature expansion has nonnegative coefficients: each coefficient is a product of nonnegative $\tanh\beta_{i}$, and

$$\langle+|^{\otimes n}B_{j}\prod_{i\in A}B_{i}|+\rangle^{\otimes n}\in\{0,1\}.$$

The denominator has the same positivity and contains an empty term. Therefore $m_{j}\geq 0$. Restoring $\beta_{j}$ reweights the two values of $B_{j}$ by $e^{\pm\beta_{j}}$, giving the exact formula

$$\Pr(B_{j}=-1)=\frac{1-m_{j}}{e^{2\beta_{j}}(1+m_{j})+(1-m_{j})}\leq\frac{1}{1+e^{2\beta_{j}}}.$$

The event $1-\Pi_{r}$ is the union of the protected-check violation events, so a union bound proves Eq. (S153). No independence assumption is involved. Since all checks are unsigned, the simultaneous $+1$ sector has nonzero weight; the normalized projection is well-defined. On this sector each protected filter is scalar. Consequently $|\psi_{\mathrm{hard}}\rangle$ is precisely the hard-protected state with all outside couplings unchanged.

The overlap of the soft and hard preparation states is $\sqrt{1-q_{r}}$. The map

$$|\varphi\rangle\longmapsto\frac{1}{\sqrt{K}}\sum_{q}|q\rangle_{R}Z^{\ell(q)}|\varphi\rangle$$

is an isometry: its squared norm is the average of $K$ identical squared norms, because the reference labels are orthogonal and every $Z^{\ell(q)}$ is unitary. Each representative also commutes with $\Pi_{r}$. The two reference–code purifications therefore have overlap $\sqrt{1-q_{r}}$, and the pure-state trace-distance formula [29] gives distance $\sqrt{q_{r}}$. Apply a common Stinespring dilation of the noise and trace out the physical output. Contractivity [21, Sec. 3.3] gives the first inequality in Eq. (S154), and the same bound holds for the environment marginals.

Finally, the triangle inequality gives

$$\begin{split}\varepsilon_{\mathrm{soft}}-\varepsilon_{\mathrm{hard}}&\leq\frac{1}{2}\|\rho_{RE}^{\mathrm{soft}}-\rho_{RE}^{\mathrm{hard}}\|_{1}+\frac{1}{2}\|\rho_{E}^{\mathrm{soft}}-\rho_{E}^{\mathrm{hard}}\|_{1}\\ &\leq 2\sqrt{q_{r}}.\end{split}$$

A full transpose, if used to identify these states with the AQEC matrix convention, leaves all trace norms unchanged. ∎

Combining Lemma 3.9 with (S123) and (S129), and using $\|B\|_{1}=2\varepsilon$, gives

$$\|B_{\mathrm{soft}}\|_{1}\leq\exp\!\left[\frac{U\lambda^{M(r)}}{1-\lambda}\right]-1+4\sqrt{|\mathcal{P}_{r}|}\,e^{-\beta_{R}}.$$

This proves the main-text finite-strength enhancement theorem. The counting convention used here absorbs the local constant into $\mu$. At fixed $k$, $U\lambda^{M(r)}\to 0$ and $\sqrt{|\mathcal{P}_{r}|}e^{-\beta_{R}}\to 0$ imply both $D_{\mathrm{AQEC}}\to 0$ and $F_{e}^{\star}\to 1$ by Lemma 2.9. The direct estimate in Lemma 3.6 remains a separate bound. Its sufficient condition $U\operatorname{sech}\beta_{R}\to 0$ is stronger than the soft–hard condition for the toric neighborhoods below, and does not supply their stated strength coefficient for every $\delta>0$. The dependence on a growing logical register is treated at the end of this Note.

### 3.6 Resource estimates and the logarithmic strength scale

The two suppression mechanisms lead to separate choices of protection width and measurement strength. Their combination gives the main-text corollary on toric resources and logarithmic strength. The distance $d$ in these statements is the distance of the ideal code; in the two toric families under consideration, $d=L$. The exact Knill–Laflamme distance of the finite-strength subspace is not being used as a growing parameter. Take a fixed number of straight representatives, so $U\leq Cd$, and choose a fixed positive noise envelope $0<\lambda_{0}<1$ with $\lambda\leq\lambda_{0}$. This also includes zero physical noise and keeps the explicit width formulas below well defined.

Fix $\delta>0$. Lemma 3.7 permits the choices

$$\begin{split}r_{\mathrm{2D}}&=\left\lceil\frac{(1+\delta)\log d}{|\log\lambda_{0}|}\right\rceil,\\ r_{\mathrm{3D}}&=\left\lceil\sqrt{\frac{(1+\delta)\log d}{|\log\lambda_{0}|}}\right\rceil.\end{split}$$

The corresponding minimum silent sizes obey $\lambda^{M(r)}\leq d^{-1-\delta}$. Therefore (S143) and Lemma 3.5 give

$$\varepsilon_{\mathrm{hard}}=O(d^{-\delta}).$$

All tube widths are sublinear in $L$, so the distinct-translate assumption of Lemma 3.7 holds for sufficiently large $d$.

A two-dimensional strip contains $O(dr)$ protected plaquettes. A three-dimensional tube contains $O(dr^{2})$: there are $O(r^{2})$ transverse positions along a string of length $d$, and each position touches a bounded number of plaquettes. Both choices in (S160) consequently use

$$|\mathcal{P}_{r}|=O(d\log d).$$

With a common enhanced strength

$$\beta_{R}=\left(\frac{1}{2}+\delta\right)\log d,$$

Lemma 3.9 gives

$$q_{r}=O(d^{-2\delta}\log d),\qquad\varepsilon_{\mathrm{soft}}=O\!\left(d^{-\delta}\sqrt{\log d}\right)\longrightarrow 0.$$

The recovery and entropy bounds in Lemma 2.9 then imply $F_{e}^{\star}\to 1$ and $D_{\mathrm{AQEC}}\to 0$ for fixed $k$. The bulk measurement strength can remain fixed and finite throughout this construction. The widths differ, although the two constructions have the same asymptotic enhanced-check count. Counting all measured plaquette checks gives $N_{\rm chk}=d^{2}$ in two dimensions and $N_{\rm chk}=3d^{3}$ in three, including the checks related by stabilizer redundancies. Hence

$$\frac{|\mathcal{P}_{r}|}{N_{\rm chk}}=\begin{cases}O(\log d/d),&\text{two dimensions},\\ O(\log d/d^{2}),&\text{three dimensions}.\end{cases}$$

These are the first two fractions in the main-text resource table.

The logarithmic strength scale is also necessary within these protocols. To compare the lower and upper statements, take every enhanced check to have strength exactly $\beta_{R}$ and keep the exterior strength fixed. Along one straight selected representative, its $d$ edges have the same nonzero logical membership column and pairwise disjoint syndromes. Every syndrome lies inside the protected tube and contains two checks in two dimensions or four in three dimensions. The proof of Lemma 2.7 thus applies with the common incident strength $\beta_{R}$: it uses the lower kernel bound for a single edge and the upper kernel bound for a pair of these edges, and both involve only their incident checks. The exterior couplings do not enter these bounds. Consequently, vanishing total AQEC entropy requires

$$\begin{split}\beta_{R}-\tfrac{1}{4}\log d&\longrightarrow+\infty\quad\text{in two dimensions},\\ \beta_{R}-\tfrac{1}{8}\log d&\longrightarrow+\infty\quad\text{in three dimensions}.\end{split}$$

For fixed $k$, these are necessary for asymptotically faithful recovery as well, by Lemma 2.9. Together with (S163), they establish necessity and sufficiency of the logarithmic order. They do not identify an optimal leading coefficient or a necessary protection width. If the upper-bound hypothesis is stated only as $\beta_{j}\geq\beta_{R}$, its lower parameter $\beta_{R}$ alone does not constrain the actual strengths from above; the necessity statement concerns the common strength used by the specified protocol.

For a family satisfying the confinement hypothesis of Lemma 3.8, write $\gamma=1+\kappa/\Delta_{Z}>1$. The sufficient hard-state condition is

$$|\log\lambda_{0}|\min(T,\gamma^{r})-\log U\longrightarrow+\infty.$$

Assume $U\to\infty$. It suffices to have $T\geq c\log U$ and $\gamma^{r}\geq c\log U$, with $c>1/|\log\lambda_{0}|$. Good linear confinement provides this cutoff because $U\leq n$ and its polynomial cutoff eventually exceeds $c\log U$. Taking

$$r=\left\lceil\frac{\log(c\log U)}{\log\gamma}\right\rceil$$

gives $r=O(\log\log U)$ and $U\lambda^{M(r)}\leq U^{1-c|\log\lambda_{0}|}\to 0$.

The enhanced-check count follows from the bounded degree of $G_{Z}$. Let $D_{G}\geq 2$ be a uniform degree bound. The union of radius-$r$ neighborhoods about the $U$ anchor qubits contains at most $CU(D_{G}+1)^{r}$ qubits. Each qubit touches at most $\Delta_{Z}$ measured checks, so enhancing exactly the checks touching $N_{r-1}(R)$ requires

$$\begin{split}|\mathcal{P}_{r}|&\leq\min\{N_{\rm chk},CU(\log U)^{\nu}\},\\ \nu&=\frac{\log(D_{G}+1)}{\log\gamma}.\end{split}$$

Here $C$ is independent of code size, and $N_{\rm chk}$ counts the same measured $Z$ checks as the numerator. For $\beta_{R}=(\tfrac{1}{2}+\delta)\log U$, the soft–hard correction is bounded by

$$4\sqrt{|\mathcal{P}_{r}|}e^{-\beta_{R}}=O\!\left(U^{-\delta}(\log U)^{\nu/2}\right)\longrightarrow 0.$$

Together with the hard-state estimate, this proves the confinement row in the main-text resource table for fixed $k$. Its enhanced fraction vanishes under the additional condition $U(\log U)^{\nu}=o(N_{\rm chk})$.

More generally, for finite strengths and nonempty protected sets, Lemma 3.9 adds the condition

$$\beta_{R}-\tfrac{1}{2}\log|\mathcal{P}_{r}|\longrightarrow+\infty.$$

If the protected set is empty, the soft–hard correction is exactly zero; the equivalent product condition $\sqrt{|\mathcal{P}_{r}|}e^{-\beta_{R}}\to 0$ remains well defined in either case. Alternatively, the direct finite-strength bound in Lemma 3.6 uses $\beta_{R}-\log U\to+\infty$. Which estimate is smaller depends on the actual enhanced-check count. The confinement inequality controls the minimum silent support only up to $T$; it gives neither an unrestricted exponential growth law nor a small aggregate footprint by itself.

### 3.7 A growing logical register

Protecting a growing register requires accounting for all vulnerable logical supports and for the distinction between total leakage and leakage density. The recovery theorem also applies when the selected number $k$ and the union size $U$ grow, provided the local constants remain uniform. The average over logical pairs in (S123) prevents an additional factor $K=2^{k}$ from appearing in the trace-norm estimate. In particular, the direct finite-strength bound gives

$$\varepsilon\leq\frac{1}{2}\left\{\exp\!\left[\frac{U}{1-\lambda}\bigl(\lambda\operatorname{sech}\beta_{R}+\lambda^{M(r)}\bigr)\right]-1\right\}.$$

With a fixed $0<\lambda_{0}<1$ and $\lambda\leq\lambda_{0}$, it therefore suffices that

$$\beta_{R}-\log U\to+\infty,\qquad|\log\lambda_{0}|M(r)-\log U\to+\infty$$

to obtain $\varepsilon\to 0$ and faithful entanglement recovery of the entire selected register. Its entropy per logical qubit vanishes as well. Indeed, Lemma 2.9 implies

$$\frac{D_{\mathrm{AQEC}}}{k}\leq\varepsilon\log 2+\frac{1+\varepsilon}{k}h_{2}\!\left(\frac{\varepsilon}{1+\varepsilon}\right)\longrightarrow 0.$$

To force the total entropy to vanish, it suffices instead that $k\varepsilon\to 0$. Applied to (S172), this amounts to replacing $U$ by $kU$ in both sufficient conditions (S173). Under confinement, the minimum $M(r)\geq\min(T,\gamma^{r})$ is used in either version; the cutoff must reach the logarithm of $U$ or of $kU$, respectively.

The soft–hard route has a corresponding distinction. Full-register recovery follows from a vanishing hard-state bound and $\sqrt{|\mathcal{P}_{r}|}e^{-\beta_{R}}\to 0$. A sufficient condition for vanishing total entropy is

$$kU\lambda^{M(r)}\to 0,\qquad k\sqrt{|\mathcal{P}_{r}|}\,e^{-\beta_{R}}\to 0.$$

These explicit factors matter when many representatives are protected. The anchor count is the size of their actual union, not the length of one representative.

Finally, consider the aggregate lower bound under independent noise at fixed $0<p<1$. Suppose checks outside an enhanced set $\mathcal{P}_{\mathrm{hi}}$ have strength at most fixed $\beta_{0}$, and let $F_{\mathrm{hi}}=\bigcup_{j\in\mathcal{P}_{\mathrm{hi}}}\operatorname{supp}B_{j}$ be the qubits touched by that set. The binary matrix with rows $\ell_{1},\ldots,\ell_{k}$ has rank $k$. Deleting its columns in $F_{\mathrm{hi}}$ reduces rank by at most $|F_{\mathrm{hi}}|$. Among the remaining columns, one can therefore select at least $(k-|F_{\mathrm{hi}}|)_{+}$ independent logical parities. Their qubits touch only checks with strength at most $\beta_{0}$, giving $\kappa_{\beta}(e)\geq e^{-\beta_{0}\Delta_{Z}}$. Applying Lemma 2.6 to these independent parities yields

$$\frac{D_{\mathrm{AQEC}}}{k}\geq 2p(1-p)e^{-2\beta_{0}\Delta_{Z}}\left(1-\frac{|F_{\mathrm{hi}}|}{k}\right)_{+}.$$

Here $(x)_{+}=\max\{x,0\}$. If each measured check has weight at most a constant $w_{Z}$, then $|F_{\mathrm{hi}}|\leq w_{Z}|\mathcal{P}_{\mathrm{hi}}|$. Vanishing entropy density requires $|F_{\mathrm{hi}}|\geq[1-o(1)]k$. At constant encoding rate $k=\Theta(n)$, this entails $\Omega(n)$ enhanced checks, as stated in the main-text corollary on the cost of protecting a growing logical register. An $O(\log\log n)$ protection radius can coexist with this extensive footprint. Conversely, a vanishing encoding rate alone does not ensure that the union of selected representatives is subextensive.

## Supplementary Note 4: Enhanced Wilson loops and logical operations

Recovering each selected encoding does not yet establish that two distant representatives implement the same logical action. This Supplementary Note addresses that remaining question through the main-text Wilson-restoration theorem and the encoded-CNOT corollary. The bulk coupling remains fixed while only checks near the representatives are strengthened. In three dimensions, the finite-torus gauge measure in Eq. (S19) turns Wilson restoration into a bound on dual clusters that obstruct a plaquette filling. All chains and intersection numbers have coefficients in $\mathbb{F}_{2}$; $\partial$ and $\delta$ denote boundary and coboundary.

### 4.1 The two-dimensional obstruction

Take two straight representatives separated by $a$, with $\alpha L\leq a\leq(1-\alpha)L$ for fixed $0<\alpha<1/2$. Enhanced strips of width $r=o(L)$ leave order $L^{2}$ unprotected plaquettes in each complementary filling. Lemma 1.2 therefore gives

$$0\leq\langle W\rangle\leq 2\exp[-c|\log\tanh\beta|L^{2}]\longrightarrow 0$$

for fixed $0<\beta<\infty$, whatever the nonnegative couplings inside the tubes, including infinite couplings. At $\beta=0$, the expectation is exactly zero as long as each complementary filling contains an unprotected plaquette. This proves the two-dimensional part of the main-text Wilson-restoration theorem; its condition on unprotected area is essential.

### 4.2 Finite-torus duality and the subcritical probability bound

The three-dimensional argument adapts the random-cluster and dual-linking methods used in the perimeter-law proof of Duncan and Schweinhart [15, Secs. 5, 7, and 9]. Here we need finite-volume estimates for two winding representatives with enhanced couplings near their supports. Since $W(C)$ is diagonal in the computational basis, its expectation in the prepared quantum state is exactly its average in the gauge measure of Eq. (S19). The plaquette random-cluster representation expresses this average as the probability that an open filling of $C$ exists. We derive this identity below from the coupling construction of Ref. [15, Sec. 5.1], allowing each plaquette its own coupling. On the torus, winding dual clusters modify the induced dual measure through a bounded topological weight.

The local gauge action satisfies $\beta_{p}B_{p}=2\beta_{p}\mathbf{1}_{\{B_{p}=+1\}}-\beta_{p}$, so the indicator-action coupling used in Refs. [15, 16] is $2\beta_{p}$. The resulting plaquette random-cluster model has cluster weight $q=2$. Let $A$ consist of its open primal plaquettes and the full primal one-skeleton. A dual edge $e=p^{*}$ is open in the complementary graph $D$ precisely when the corresponding primal plaquette $p$ is absent from $A$. The graph $D$ includes all dual vertices, including isolated ones. The configurations $D$ describe the auxiliary statistical model used to evaluate the prepared-state overlap.

###### Lemma 4.1 (Exact dual law and the Wilson filling event).

For each primal plaquette $p$ and its dual edge $e=p^{*}$, set

$$\theta_{p}=1-e^{-2\beta_{p}},\qquad p_{e}^{*}=\frac{2(1-\theta_{p})}{\theta_{p}+2(1-\theta_{p})}=\frac{2}{e^{2\beta_{p}}+1}.$$

Here $\theta_{p}$ and $p_{e}^{*}$ are parameters of the primal plaquette and dual edge weights, respectively. They are not the marginal occupation probabilities: the cluster weights correlate the occupations. Neither is the physical noise probability used in the AQEC calculation. The Fortuin–Kasteleyn (FK) random-cluster measure on the periodic dual graph is the probability distribution [19, 20]

$$\phi_{L,\boldsymbol{p}^{*},2}(D)\propto 2^{c(D)}\prod_{e\in D}p_{e}^{*}\prod_{e\notin D}(1-p_{e}^{*}),$$

normalized by summing these weights over all edge configurations. Here $c(D)$ counts the connected components of the periodic graph, including isolated vertices. The cluster weight is $q=2$; summing over the two Ising spin assignments on each component gives the factor $2^{c(D)}$. For a dual configuration $D$, define

$$h(D)=\operatorname{rank}\operatorname{im}\bigl[H_{1}(D)\longrightarrow H_{1}(\mathbb{T}_{L}^{3})\bigr]\in\{0,1,2,3\}.$$

The induced dual law is

$$\nu^{*}(D)=\frac{2^{-h(D)}\phi_{L,\boldsymbol{p}^{*},2}(D)}{\displaystyle\sum_{D^{\prime}}2^{-h(D^{\prime})}\phi_{L,\boldsymbol{p}^{*},2}(D^{\prime})}.$$

For every $C=\partial S$,

$$\langle W(C)\rangle=\Pr\{C\text{ is the boundary of a chain of open primal plaquettes}\}.$$

The probability is taken over $A$ in the gauge/random-cluster coupling. In particular, for every dual-edge event $E$,

$$\frac{1}{8}\phi_{L,\boldsymbol{p}^{*},2}(E)\leq\nu^{*}(E)\leq 8\phi_{L,\boldsymbol{p}^{*},2}(E),$$

uniformly in the local couplings.

###### Proof.

The finite-volume coupling in Ref. [15, Sec. 5.1] is stated for uniform parameters. Its product construction gives the inhomogeneous coupling used here, as the calculation below shows. For torus duality, Sec. 4.3 of Ref. [16] introduces a homologically reweighted, or balanced, measure and proves its exact duality in Theorem 18. We retain the ordinary gauge weights and compute their dual explicitly for $q=2$, obtaining the factor $2^{-h(D)}$ in Eq. (S180).

The identity $e^{\beta_{p}B_{p}}=e^{\beta_{p}}[(1-\theta_{p})+\theta_{p}\mathbf{1}_{\{B_{p}=+1\}}]$ gives the marginal weight

$$\Pr(A)\propto\prod_{p\in A}\theta_{p}\prod_{p\notin A}(1-\theta_{p})\,2^{b_{1}(A)},$$

where $b_{i}(A)=\dim H_{i}(A;\mathbb{F}_{2})$. To see the power of two, write $N_{e}$ and $N_{v}$ for the numbers of primal edges and vertices. The number of edge cochains satisfying the checks selected by $A$ is $2^{N_{e}-\operatorname{rank}(\partial_{2}|_{A})}=2^{N_{v}-1+b_{1}(A)}$. The factor $2^{N_{v}-1}$ is independent of $A$. Conditional on $A$, the allowed cochains are uniform in this linear space. The character $(-1)^{s(C)}$ averages to one if $C\in\operatorname{im}(\partial_{2}|_{A})$ and to zero otherwise. This is linear duality over $\mathbb{F}_{2}$, and proves Eq. (S181).

Put $N=L^{3}$ and retain $c(D)$ for the number of dual connected components. The ranks needed to dualize Eq. (S183) are

$$\begin{split}b_{2}(A)&=c(D)-1+3-h(D),\\ b_{1}(A)&=|D|-N+c(D)+3-h(D).\end{split}$$

For the first identity, dualize primal two-cycles to dual one-cocycles and restrict them to $D$. Exact dual one-cocycles, restricted to this graph, form a space of dimension $N-c(D)$. Modulo this space, the restrictions of the three global cohomology classes have rank $h(D)$, by the homology–cohomology pairing. The full space of primal two-cycles has dimension $(N-1)+3$. The kernel of restriction therefore has dimension $(N-1)+3-[N-c(D)+h(D)]$. This kernel consists precisely of the two-cycles supported in $A$. Since the complex $A$ has no three-cells, its dimension is $b_{2}(A)$, proving the first identity. The full one-skeleton is connected. Applying Euler’s identity with $N_{e}=3N$ and $|A|=3N-|D|$ gives the second identity.

Substituting Eq. (S184) into Eq. (S183) produces the factor $2^{|D|}2^{c(D)}2^{-h(D)}$, apart from a constant. The first factor changes the local odds according to

$$\frac{p_{e}^{*}}{1-p_{e}^{*}}=\frac{2(1-\theta_{p})}{\theta_{p}},\qquad e=p^{*}.$$

After normalization, the remaining product is the ordinary FK weight $2^{c(D)}\prod_{e\in D}p_{e}^{*}\prod_{e\notin D}(1-p_{e}^{*})$ multiplied by $2^{-h(D)}$. This proves Eq. (S180). Both the tilt and its normalizing sum belong to $[1/8,1]$, proving Eq. (S182). The calculation initially assumes finite positive couplings; zero and infinite couplings follow by continuity on the finite torus. ∎

The factor $2^{-h(D)}$ accounts for the winding cycles of the dual graph. Its bounded size allows estimates from periodic FK to be transferred to the gauge model with a uniform constant.

###### Lemma 4.2 (Uniform subcritical cluster tail).

Fix a background coupling satisfying

$$p^{*}(\beta)=\frac{2}{e^{2\beta}+1}<p_{c}^{\mathrm{FK}}(2;\mathbb{Z}^{3}).$$

Here $p_{c}^{\mathrm{FK}}(2;\mathbb{Z}^{3})$ is the critical bond parameter of the homogeneous random-cluster model on the infinite cubic lattice with cluster weight $q=2$. For every inhomogeneous profile $0\leq p_{e}^{*}\leq p^{*}(\beta)$, there are positive constants $C_{\beta},\xi_{\beta},c_{\beta}$, independent of $L$ and of the profile, such that for every dual vertex $v$ and $1\leq R\leq L/4$,

$$\displaystyle\nu^{*}\{v\longleftrightarrow\partial B_{R}(v)\} \displaystyle\leq C_{\beta}e^{-R/\xi_{\beta}},$$

$$\displaystyle\nu^{*}\{\text{some cluster has periodic diameter at least }L/4\} \displaystyle\leq C_{\beta}L^{3}e^{-c_{\beta}L}.$$

Here $B_{R}(v)$ is a ball in the graph distance of the dual cubic lattice; for the stated range of $R$ it lifts to a ball in $\mathbb{Z}^{3}$. The connection event means an open path from $v$ to the boundary of this ball. Periodic diameter refers to the ambient periodic lattice distance, not the internal path length of a cluster.

###### Proof.

First work with the ordinary periodic FK measure. Conditioning on all edges outside the lifted ball $B_{R}(v)$ induces a partition of its boundary vertices according to their connections through the exterior. For $q=2$, the fully wired boundary condition, which identifies all boundary vertices, dominates every such partition. These comparisons and monotonicity in the edge parameters are standard random-cluster properties [20, Chs. 3–4]. They bound the conditional connection probability by that of the homogeneous wired ball with parameter $p^{*}(\beta)$.

The finite wired-volume estimate of Theorem 1.2 in Ref. [39] is also used as Theorem 36 in the perimeter-law proof of Ref. [15]. To apply it, take unit nearest-neighbor couplings $J_{e}=1$. Its inverse-temperature parameter, denoted $b_{\mathrm{FK}}$ here, enters the FK edge odds as $e^{b_{\mathrm{FK}}}-1$. Hence the conversion is

$$b_{\mathrm{FK}}=-\log[1-p^{*}(\beta)]=-\log\tanh\beta.$$

Condition (S186) places $b_{\mathrm{FK}}$ below the critical value $-\log[1-p_{c}^{\mathrm{FK}}(2;\mathbb{Z}^{3})]$. The cited theorem gives exponential decay of the center-to-boundary connection probability in each finite wired graph-distance ball. The comparison above makes the bound uniform in the exterior configuration and in the enhanced edge parameters. This is the part of the cited theorem used here; the conversion to the inhomogeneous torus and the Wilson estimate require the additional arguments in this note. Averaging over the exterior and applying the factor-eight comparison in Eq. (S182) proves Eq. (S187) for the actual dual gauge law $\nu^{*}$.

A cluster of periodic diameter at least $L/4$ contains a vertex with an open path reaching periodic distance at least $\lfloor L/8\rfloor$. A union bound over the $L^{3}$ vertices and Eq. (S187) prove Eq. (S188). Bounded small values of $L$ are absorbed in the constants. ∎

Condition (S186) is the strict perimeter-law side of the transition identified in Ref. [15], after converting the action convention. We require fixed background coupling on this side; the constants need not remain bounded as the transition is approached. The finite wired-volume estimate in Lemma 4.2 supplies the input needed for distant winding representatives. Infinite-volume rectangular-loop asymptotics, including the low-temperature expansion of Ref. [17], do not by themselves give this estimate on a finite torus.

### 4.3 Tube geometry and boundary restoration

The cluster tail becomes useful once a geometric obstruction is identified. A small dual cluster can prevent a filling only when it approaches the Wilson boundary. Hardening a tube around that boundary therefore leaves only large, exponentially unlikely obstructions. The linking criterion in Ref. [15, Sec. 7] is formulated in the lattice and box setting. For the two winding representatives considered here, we construct the obstruction directly on the torus and apply the intersection argument after lifting each small cluster to a local box.

Take straight $x$-directed representatives at $(y,z)=(0,0)$ and $(a,0)$, where $\alpha L\leq a\leq(1-\alpha)L$ for fixed $0<\alpha\leq 1/2$. Let $C$ be their union, $|C|=2L$, and let $S$ be the intervening flat strip, so that $\partial S=C$. Choose a fixed local periodic cell-incidence distance $\operatorname{dist}_{L}$ between primal and dual cells and define

$$T_{r}^{*}(C)=\{e^{*}:\operatorname{dist}_{L}(e^{*},C)<r\},\qquad\mathcal{P}_{r}=\{p:p^{*}\in T_{r}^{*}(C)\}.$$

Changing to an equivalent local lattice distance changes only geometric constants. The cell-incidence distance used here and the qubit check-graph distance of Supplementary Note 3 are comparable by constants independent of $L$. Consequently a full tube of radius $r$ contains the protected plaquette ribbons of Lemma 3.7 at a width proportional to $r$. We assume $1\leq r\leq c_{\alpha}L$, where $0<c_{\alpha}<\min\{\alpha/8,1/16\}$. In particular,

$$|\mathcal{P}_{r}|\leq C|C|(r+1)^{2}.$$

The two-dimensional analogue has $|\mathcal{P}_{r}|=O(|C|(r+1))$.

###### Lemma 4.3 (A local obstruction must approach the boundary).

Let a connected dual cluster $\Gamma$ have periodic diameter $s<L/4$. Suppose it contains an Eulerian chain $\gamma$ with $\gamma\cdot S=1$, where the dot denotes mod-two intersection. Then $\gamma$ is null-homologous and

$$\operatorname{dist}_{L}(\Gamma,C)\leq c_{f}(s+1)$$

for a geometric constant $c_{f}$. In particular, if $\Gamma$ avoids $T_{r}^{*}(C)$, then $s\geq c_{g}r$ for a fixed $c_{g}>0$. An obstruction at diameter scale $s$ can be anchored among at most $C|C|(s+1)^{2}$ dual edges.

###### Proof.

Choose a vertex of $\Gamma$ as origin and lift each cluster vertex to its nearest coordinate representative. Because $s<L/4$, these representatives lie in a cubical box of side $2s+O(1)$. They preserve cluster edges: a spurious jump by a full period would require a coordinate separation at least $L-1$, larger than the span of this box. Thus the whole cluster lifts to a contractible cubical box. Bounded small sizes can be incorporated by changing geometric constants.

The lifted Eulerian chain is a cycle and bounds a dual two-chain $A_{\gamma}$ inside the box. Each filling cell lies within $c_{f}(s+1)$ of $\Gamma$. The boundary–intersection identity on the torus gives

$$1=\gamma\cdot S=(\partial A_{\gamma})\cdot S=A_{\gamma}\cdot\partial S=A_{\gamma}\cdot C.$$

Hence the filling meets $C$, proving Eq. (S191). If $\Gamma$ avoids the tube, then $r\leq c_{f}(s+1)$. Decreasing a positive geometric constant $c_{g}$ covers the bounded small-$r$ cases and gives $s\geq c_{g}r$ for an obstruction.

A neighborhood of radius $O(s+1)$ around the two length-$L$ lines contains at most $C|C|(s+1)^{2}$ dual edges. Equation (S191) guarantees that $\Gamma$ has an edge in this neighborhood. Choose the first such edge under a fixed ordering as its anchor. This proves the anchor count without counting the volume of the entire filling $S$. ∎

###### Lemma 4.4 (Hard boundary enhancement restores the Wilson overlap).

Assume Eq. (S186), put $\beta_{p}=\infty$ on $\mathcal{P}_{r}$, and put $\beta_{p}=\beta$ elsewhere. There are positive constants, uniform in $L$ and $r$, such that

$$1-\langle W(C)\rangle_{\mathrm{hard}}\leq C_{\beta}|C|(r+1)^{2}e^{-c_{g}r/\xi_{\beta}}+C_{\beta}L^{3}e^{-c_{\beta}L}.$$

The geometric and decay constants may be adjusted from those in the preceding lemmas.

###### Proof.

Hard protection sets every dual parameter in $T_{r}^{*}(C)$ to zero, so all dual clusters avoid this tube. Exclude first the event of a cluster with periodic diameter at least $L/4$. Its probability is bounded by the second term in Eq. (S193).

Suppose that $C$ fails to bound a chain of open primal plaquettes. Linear duality supplies an edge cochain $a$ such that $\delta a|_{A}=0$ and $a(C)=1$. Its dual chain $z=*\delta a$ is supported on $D$, satisfies $\partial z=0$ and $[z]=0$, and obeys

$$z\cdot S=(\delta a)(S)=a(\partial S)=1.$$

Split $z$ over the connected components of $D$. Each part is Eulerian, since different components share no vertices. On the event under consideration every component has diameter below $L/4$, so each part lifts to a local box and is null-homologous. Equation (S194) implies that at least one part has odd intersection with $S$. This step includes disconnected witnesses; possible nonlocal components have already been included in the excluded macroscopic event.

Let $\Gamma$ contain an odd part. Lemma 4.3 implies that its diameter is at least $c_{g}r$. At a dyadic diameter scale $[s,2s)$ it has an anchor among $C|C|(s+1)^{2}$ edges. From an endpoint of an anchor, a cluster of diameter at least $s$ contains an open connection to distance at least $s/2$, up to a fixed lattice constant. Use Eq. (S187) and sum over anchors and dyadic scales. The summation is controlled by the elementary bound

$$\sum_{j\geq 0}(2^{j}s_{0}+1)^{2}e^{-a2^{j}s_{0}}\leq C_{a}(s_{0}+1)^{2}e^{-as_{0}/2},\qquad s_{0}\geq 1,\quad a>0.$$

Indeed, one half of each exponential is bounded by $e^{-as_{0}/2}$; the remaining half absorbs the growth of $4^{j}$ in the polynomial prefactor and yields a summable series uniformly for $s_{0}\geq 1$. Taking $s_{0}$ of order $\max\{1,c_{g}r\}$ and adjusting constants gives the first term in Eq. (S193). Finally, Eq. (S181) identifies the filling-failure probability with the Wilson deficit. ∎

The anchor count is the reason the leading prefactor depends on the boundary length and tube cross-section. The proof does not require strengthening the plaquettes throughout the strip $S$. The second term separately controls obstructions that explore the topology of the finite torus.

###### Lemma 4.5 (Finite-strength boundary enhancement).

Assume Eq. (S186). If $\beta_{p}\geq\beta_{R}\geq\beta$ on $\mathcal{P}_{r}$ and $\beta_{p}=\beta$ elsewhere, then

$$\begin{split}1-\langle W(C)\rangle_{\mathrm{soft}}\leq{}&C_{\beta}|C|(r+1)^{2}e^{-c_{g}r/\xi_{\beta}}+C_{\beta}L^{3}e^{-c_{\beta}L}\\ &+16|\mathcal{P}_{r}|e^{-2\beta_{R}}.\end{split}$$

Consequently, for fixed $b>1$ and $\delta>0$, the choices

$$r=b\frac{\xi_{\beta}}{c_{g}}\log L,\qquad\beta_{R}=\left(\frac{1}{2}+\delta\right)\log L$$

(rounding $r$ upward to an integer) suffice for $\langle W(C)\rangle_{\mathrm{soft}}\to 1$ as $L\to\infty$. The condition $\beta_{R}\geq\beta$ holds for all sufficiently large $L$.

###### Proof.

Let $E_{r}$ be the event that at least one protected dual edge is open. For ordinary FK with cluster weight two, the conditional open probability of an edge is at most its parameter. On the tube, $p_{e}^{*}\leq 2e^{-2\beta_{R}}$. A union bound and Eq. (S182) therefore give

$$\nu^{*}(E_{r})\leq 16|\mathcal{P}_{r}|e^{-2\beta_{R}}.$$

Conditional on $E_{r}^{c}$, all protected dual edges are closed. Their local factors are constant, and the remaining weight in Eq. (S180) is exactly the hard-tube weight: $c(D)$ and $h(D)$ depend on the edge configuration, not on the values of its parameters. Thus the conditional filling-failure probability is the hard-tube deficit. Splitting according to $E_{r}$ bounds the soft deficit by that hard deficit plus $\nu^{*}(E_{r})$, proving Eq. (S196).

Using $|C|=2L$ and Eq. (S190), the three contributions under Eq. (S197) are respectively $O(L^{1-b}\log^{2}L)$, $O(L^{3}e^{-c_{\beta}L})$, and $O(L^{-2\delta}\log^{2}L)$. They vanish, and the required geometric condition $r\leq c_{\alpha}L$ holds for all sufficiently large $L$. ∎

Lemma 4.5 proves the three-dimensional Wilson-restoration statement in the main text. The same full tubes also restore AQEC for each chosen encoding under the fixed low-noise condition $\lambda\leq\lambda_{0}<1$ of Supplementary Note 3. Indeed, the ribbons contained in these tubes impose a minimum silent distinguishing size proportional to $r^{2}$, by Lemma 3.7. With $r$ proportional to $\log L$, the hard-projection activity in Eq. (S143) is $O(Le^{-c(\log L)^{2}})$ for some fixed $c>0$. The soft–hard correction in Eq. (S154) is $O(\sqrt{L(r+1)^{2}}e^{-\beta_{R}})=O(L^{-\delta}\log L)$. Both vanish, so the recovery and entropy bounds of Lemma 2.9 apply to each fixed logical qubit. The preparation uses $O(L\log^{2}L)$ enhanced plaquettes out of $3L^{3}$, a fraction $O(\log^{2}L/L^{2})$.

The radius $O(\log L)$ is sufficient for this joint conclusion, whereas AQEC alone has the sufficient radius $O(\sqrt{\log L})$ established in Supplementary Note 3. Comparing these constructions does not prove that Wilson restoration requires a larger radius. Their assumptions also play different roles: low physical noise controls recovery, and subcriticality of the dual bulk controls the Wilson overlap.

### 4.4 Encoding distance and recovery with a common channel

The representative overlap determines both the distinguishability of two encodings and the cost of recovering without a record of which one was used. Let $Q$ denote the entire $n$-qubit physical system, and let $\mathcal{H}_{L}$ be the two-dimensional logical input space. Both representatives are enhanced in the same preparation; $|\psi_{\beta}\rangle$ therefore includes the full, inhomogeneous measurement-strength profile. For $i=1,2$, define

$$V_{i}:\mathcal{H}_{L}\longrightarrow\mathcal{H}_{Q},\qquad V_{i}\bigl(a|0\rangle_{L}+b|1\rangle_{L}\bigr)=a|\psi_{\beta}\rangle+bZ^{\ell_{i}}|\psi_{\beta}\rangle.$$

The index $i$ labels the representative defining the image of $|1\rangle_{L}$. A complementary physical logical $X$ operator stabilizes $|\psi_{\beta}\rangle$ and anticommutes with both $Z^{\ell_{i}}$. The two codewords within each encoding therefore belong to opposite exact symmetry sectors. They are normalized and orthogonal, so $V_{i}^{\dagger}V_{i}=I_{L}$.

Write $w=\langle\psi_{\beta}|Z^{\ell_{1}}Z^{\ell_{2}}|\psi_{\beta}\rangle$. This number belongs to $[0,1]$ by Lemmas 1.2 and 4.1, including the inhomogeneous and projective limits. The shared zero codeword and the vanishing cross-sector matrix elements give

$$V_{1}^{\dagger}V_{2}=\operatorname{diag}(1,w)$$

in the ordered logical basis $(|0\rangle_{L},|1\rangle_{L})$. The channel associated with $V_{i}$ is $\mathcal{V}_{i}(\rho_{L})=V_{i}\rho_{L}V_{i}^{\dagger}$. All recovery channels below act on the entire physical system and output one logical qubit. They are not assumed to be spatially local or efficiently implementable.

###### Lemma 4.6 (Distance between the encoding channels).

For these encodings,

$$\frac{1}{2}\lVert\mathcal{V}_{1}-\mathcal{V}_{2}\rVert_{\diamond}=\sqrt{1-w^{2}}\leq\lVert V_{1}-V_{2}\rVert_{\infty}=\sqrt{2(1-w)}.$$

In particular, the first expression bounds the trace distance between the two encoded outputs for every logical input, including inputs entangled with an arbitrary reference system.

###### Proof.

For discrimination between two channels, the diamond norm can be optimized over pure input states with a reference system [21, Theorem 3.51]. Let $\lvert\Omega\rangle_{LR}$ be any such input and let $\rho_{L}$ be its reduced state on the logical qubit. The two encoded outputs are pure and have overlap

$${}_{LR}\langle\Omega\rvert(V_{1}^{\dagger}V_{2}\otimes I_{R})\lvert\Omega\rangle_{LR}=\operatorname{Tr}\!\left[\rho_{L}\,\operatorname{diag}(1,w)\right]=1-(1-w){}_{L}\langle 1\rvert\rho_{L}\lvert 1\rangle_{L}.$$

This real number lies in $[w,1]$. The trace distance between pure states with overlap $z$ is $\sqrt{1-|z|^{2}}$ [29], so it is at most $\sqrt{1-w^{2}}$. The input $\lvert 1\rangle_{L}$ attains this bound, without a reference system. The operator-norm equality follows from $(V_{1}-V_{2})^{\dagger}(V_{1}-V_{2})=\operatorname{diag}(0,2(1-w))$. ∎

###### Lemma 4.7 (Transfer of a fixed recovery channel).

Let $\mathcal{N}$ be the same subsequent physical noise channel for both encodings, and let $\mathcal{R}$ be a fixed recovery channel. Then

$$\frac{1}{2}\lVert\mathcal{R}\mathcal{N}\mathcal{V}_{1}-\mathcal{R}\mathcal{N}\mathcal{V}_{2}\rVert_{\diamond}\leq\sqrt{1-w^{2}}.$$

Using the same maximally entangled input as in the main text, now with $K=2$, write

$$F_{e}(\mathcal{T})=\langle\Phi_{2}\rvert(\mathrm{id}_{R}\otimes\mathcal{T})(\lvert\Phi_{2}\rangle\langle\Phi_{2}\rvert)\lvert\Phi_{2}\rangle.$$

The entanglement fidelities of the two recovered channels satisfy

$$\left|F_{e}(\mathcal{R}\mathcal{N}\mathcal{V}_{1})-F_{e}(\mathcal{R}\mathcal{N}\mathcal{V}_{2})\right|\leq\sqrt{1-w^{2}}.$$

Their errors relative to the identity also obey

$$\frac{1}{2}\lVert\mathcal{R}\mathcal{N}\mathcal{V}_{2}-\mathrm{id}_{L}\rVert_{\diamond}\leq\frac{1}{2}\lVert\mathcal{R}\mathcal{N}\mathcal{V}_{1}-\mathrm{id}_{L}\rVert_{\diamond}+\sqrt{1-w^{2}}.$$

###### Proof.

Postcomposition by a channel contracts the diamond norm [21, Proposition 3.48], giving (S202). Apply this bound to the maximally entangled input. Measuring the projector $\lvert\Phi_{2}\rangle\langle\Phi_{2}\rvert$ changes its outcome probability by at most the trace distance, proving (S203). The final statement follows from the triangle inequality for diamond norm. No conversion from entanglement fidelity to worst-case fidelity is used. ∎

The preceding lemma is sufficient for the three-dimensional application: when the chosen encoding is recoverable and $w\to 1$, a recovery selected for that encoding also works for the second encoding. This implication uses a common physical noise channel and does not give the decoder a record of the representative choice.

Nonvanishing distance between two general encoding maps would not, by itself, exclude a common recovery: two orthogonal code subspaces, for example, can carry distinguishable encoding flags. The present family has the additional structure of a shared physical codeword $\lvert\psi_{\beta}\rangle$ for logical input $\lvert 0\rangle_{L}$. The common-recovery optimum can then be evaluated exactly.

###### Lemma 4.8 (Common recovery without a representative record).

In the absence of subsequent noise, suppose that either $\mathcal{V}_{1}$ or $\mathcal{V}_{2}$ is used, and that its identity is not supplied to the recovery. The optimal worst-choice entanglement fidelity of a common recovery is

$$\max_{\mathcal{R}}\min_{i=1,2}F_{e}(\mathcal{R}\mathcal{V}_{i})=\frac{1+\sqrt{(1+w)/2}}{2}.$$

Consequently, after any common subsequent noise channel $\mathcal{N}$,

$$\inf_{\mathcal{R}}\max_{i=1,2}[1-F_{e}(\mathcal{R}\mathcal{N}\mathcal{V}_{i})]\geq\frac{1-\sqrt{(1+w)/2}}{2}.$$

###### Proof.

Within this proof, write $\lvert a\rangle=V_{1}\lvert 1\rangle_{L}$ and $\lvert b\rangle=V_{2}\lvert 1\rangle_{L}$. Both are orthogonal to $\lvert\psi_{\beta}\rangle$, and $\langle a|b\rangle=w$. First let $w<1$, and define the orthonormal physical states

$$\lvert s_{+}\rangle=\frac{\lvert a\rangle+\lvert b\rangle}{\sqrt{2(1+w)}},\qquad\lvert s_{-}\rangle=\frac{\lvert a\rangle-\lvert b\rangle}{\sqrt{2(1-w)}},\qquad c=\sqrt{(1+w)/2}.$$

They are orthogonal to $\lvert\psi_{\beta}\rangle$, and $\lvert a\rangle=c\lvert s_{+}\rangle+\sqrt{1-c^{2}}\lvert s_{-}\rangle$, $\lvert b\rangle=c\lvert s_{+}\rangle-\sqrt{1-c^{2}}\lvert s_{-}\rangle$. Consider the equally weighted mixture $\mathcal{M}=(\mathcal{V}_{1}+\mathcal{V}_{2})/2$. Its action is

$$\displaystyle\mathcal{M}(\lvert 0\rangle_{L}\langle 0\rvert_{L}) \displaystyle=\lvert\psi_{\beta}\rangle\langle\psi_{\beta}\rvert,$$

$$\displaystyle\mathcal{M}(\lvert 1\rangle_{L}\langle 1\rvert_{L}) \displaystyle=c^{2}\lvert s_{+}\rangle\langle s_{+}\rvert+(1-c^{2})\lvert s_{-}\rangle\langle s_{-}\rvert,$$

$$\displaystyle\mathcal{M}(\lvert 0\rangle_{L}\langle 1\rvert_{L}) \displaystyle=c\lvert\psi_{\beta}\rangle\langle s_{+}\rvert.$$

For an arbitrary recovery $\mathcal{R}$ with Kraus operators $R_{\mu}$, entanglement fidelity is one quarter of the sum of two correct-output population terms and two conjugate coherence terms. Each population term is at most one. The relevant coherence obeys

$$\displaystyle\left|{}_{L}\langle 0\rvert\mathcal{R}(\lvert\psi_{\beta}\rangle\langle s_{+}\rvert)\lvert 1\rangle_{L}\right| \displaystyle=\left|\sum_{\mu}{}_{L}\langle 0\rvert R_{\mu}\lvert\psi_{\beta}\rangle\langle s_{+}\rvert R_{\mu}^{\dagger}\lvert 1\rangle_{L}\right|$$

$$\displaystyle\leq\left(\sum_{\mu}|{}_{L}\langle 0\rvert R_{\mu}\lvert\psi_{\beta}\rangle|^{2}\right)^{1/2}\left(\sum_{\mu}|{}_{L}\langle 1\rvert R_{\mu}\lvert s_{+}\rangle|^{2}\right)^{1/2}\leq 1.$$

Hence $F_{e}(\mathcal{R}\mathcal{M})\leq(2+2c)/4$. By linearity of entanglement fidelity in the channel,

$$\min_{i}F_{e}(\mathcal{R}\mathcal{V}_{i})\leq\tfrac{1}{2}\sum_{i}F_{e}(\mathcal{R}\mathcal{V}_{i})=F_{e}(\mathcal{R}\mathcal{M})\leq\frac{1+c}{2}.$$

To attain the bound, take recovery Kraus operators

$$R_{+}=\lvert 0\rangle_{L}\langle\psi_{\beta}\rvert+\lvert 1\rangle_{L}\langle s_{+}\rvert,\qquad R_{-}=\lvert 1\rangle_{L}\langle s_{-}\rvert.$$

Complete these to a trace-preserving channel on the remaining physical subspace, which the encoded inputs never occupy. For both $i$, the recovered channel preserves the logical populations and multiplies the off-diagonal matrix elements by $c$. It therefore has entanglement fidelity $(1+c)/2$ for each encoder, proving (S204). At $w=1$ the encoders coincide and their isometric inverse recovers perfectly. Finally, every $\mathcal{R}\mathcal{N}$ is itself a physical-to-logical channel; optimizing over this restricted class cannot improve the noiseless optimum. This proves (S205). ∎

For the two-dimensional boundary-enhancement regime in which $w\to 0$, the last bound tends to $(1-1/\sqrt{2})/2\simeq 0.1464$. This is a lower bound on the worst-choice entanglement infidelity when the representative choice is unknown to the recovery. It is compatible with vanishing recovery error for each separately specified encoding. In three dimensions, $w\to 1$ removes this particular obstruction, while Lemma 4.7 combines with the AQEC upper bound to establish a common recovery. Neither statement asserts that two disjoint physical regions each contain an independently recoverable copy of the logical qubit.

### 4.5 Changing the boundary used for a controlled logical operation

Changing the physical boundary used for a logical operation provides another way to test representative equivalence. Here the target encoding is held fixed, and only the controlled string is changed. Use $V=V_{1}$, with $V|0\rangle_{L}=|\psi_{\beta}\rangle$ and $V|1\rangle_{L}=Z^{\ell_{1}}|\psi_{\beta}\rangle$. These are the same representatives as above: $Z^{\ell_{1}}$ and $Z^{\ell_{2}}$ commute, square to the identity, and anticommute with an exact $X$ logical operator that stabilizes $|\psi_{\beta}\rangle$. We keep the logical basis fixed, so the physical string $Z^{\ell_{1}}$ implements logical $X_{L}=|0\rangle_{L}\langle 1|_{L}+|1\rangle_{L}\langle 0|_{L}$.

###### Lemma 4.9 (Controlled-operation error from the Wilson overlap).

Let $w=\langle\psi_{\beta}|Z^{\ell_{1}}Z^{\ell_{2}}|\psi_{\beta}\rangle\in[0,1]$. For an ideal control qubit $c$, define operators on $\mathcal{H}_{c}\otimes\mathcal{H}_{Q}$, with $I_{Q}$ the physical-target identity,

$$G_{j}=|0\rangle_{c}\langle 0|_{c}\otimes I_{Q}+|1\rangle_{c}\langle 1|_{c}\otimes Z^{\ell_{j}},\qquad j=1,2.$$

The ideal gate $\operatorname{CNOT}_{c\to L}$ acts on $\mathcal{H}_{c}\otimes\mathcal{H}_{L}$. With $I_{c}$ and $I_{L}$ the identities on the control and logical input, respectively,

$$\displaystyle G_{1}(I_{c}\otimes V) \displaystyle=(I_{c}\otimes V)\operatorname{CNOT}_{c\to L},$$

$$\displaystyle V^{\dagger}Z^{\ell_{2}}V \displaystyle=wX_{L},\qquad V^{\dagger}Z^{\ell_{1}}Z^{\ell_{2}}V=wI_{L},$$

$$\displaystyle\left\|G_{2}(I_{c}\otimes V)-(I_{c}\otimes V)\operatorname{CNOT}_{c\to L}\right\|_{\infty} \displaystyle=\sqrt{2(1-w)}.$$

For control input $|1\rangle_{c}$, the probability that $G_{2}$ takes the target outside the fixed code space is $1-w^{2}$ for every target input. These statements remain valid for logical inputs entangled with an arbitrary reference system.

Writing $\mathcal{G}_{j}$ for the channel from the control and logical target to the control and physical target induced by $G_{j}(I_{c}\otimes V)$, one also has

$$\frac{1}{2}\|\mathcal{G}_{1}-\mathcal{G}_{2}\|_{\diamond}=\sqrt{1-w^{2}}.$$

###### Proof.

The identities $Z^{\ell_{1}}|\psi_{\beta}\rangle=V|1\rangle_{L}$ and $(Z^{\ell_{1}})^{2}|\psi_{\beta}\rangle=V|0\rangle_{L}$ give $Z^{\ell_{1}}V=VX_{L}$, proving Eq. (S207). The exact $X$ logical symmetry makes the expectations of $Z^{\ell_{1}}$ and $Z^{\ell_{2}}$ vanish. Since $Z^{\ell_{1}}$ and $Z^{\ell_{2}}$ commute, the diagonal entries of $V^{\dagger}Z^{\ell_{2}}V$ vanish and its off-diagonal entries both equal $w$. Similarly, $V^{\dagger}Z^{\ell_{1}}Z^{\ell_{2}}V$ has diagonal entries $w$ and vanishing off-diagonal entries. This proves Eq. (S208).

Subtracting the first controlled implementation from the second leaves only the control-$1$ block. Its squared norm is determined by

$$\bigl[(Z^{\ell_{2}}-Z^{\ell_{1}})V\bigr]^{\dagger}\bigl[(Z^{\ell_{2}}-Z^{\ell_{1}})V\bigr]=V^{\dagger}(2I_{Q}-2Z^{\ell_{1}}Z^{\ell_{2}})V=2(1-w)I_{L}.$$

The largest singular value is therefore $\sqrt{2(1-w)}$, giving Eq. (S209). Projection onto the fixed code is given by $VV^{\dagger}$. Equation (S208) gives

$$V^{\dagger}Z^{\ell_{2}}VV^{\dagger}Z^{\ell_{2}}V=(V^{\dagger}Z^{\ell_{2}}V)^{\dagger}(V^{\dagger}Z^{\ell_{2}}V)=w^{2}I_{L}.$$

For any logical state $\rho_{L}$, the probability to remain in the code after the remote string is consequently $\operatorname{Tr}(\rho_{L}w^{2}I_{L})=w^{2}$. Tensoring these operator identities with a reference identity proves the corresponding statements for entangled inputs.

Finally, the overlap of the two control–target isometries is

$$(I_{c}\otimes V^{\dagger})G_{1}^{\dagger}G_{2}(I_{c}\otimes V)=|0\rangle_{c}\langle 0|_{c}\otimes I_{L}+w|1\rangle_{c}\langle 1|_{c}\otimes I_{L}.$$

For an arbitrary pure input including a reference, the output overlap is $1-(1-w)\Pr(c=1)$ and belongs to $[w,1]$. The pure-state trace distance is at most $\sqrt{1-w^{2}}$ and attains that value for control $|1\rangle_{c}$. Convexity handles mixed inputs, proving Eq. (S210). ∎

Combining this lemma with the main-text Wilson-restoration theorem proves the encoded-CNOT corollary. In the enhanced three-dimensional regime, the two distant boundaries implement the same controlled logical operation with vanishing error. In the two-dimensional regime, using the remote representative in the fixed target encoding instead gives a leakage probability tending to one when the control is $|1\rangle_{c}$. Each representative still acts exactly as a logical $X$ for its own encoding. The distinction is whether it can replace the chosen representative while the target encoding is held fixed.

The control and controlled strings in this comparison are ideal. A controlled string can be realized algebraically as a product of controlled-$Z$ gates on its support; geometric locality, depth, and fault-tolerant implementation of those gates require a separate circuit analysis. The result is an operational consequence of representative equivalence, and places no general prohibition on other logical-CNOT constructions in two dimensions.
