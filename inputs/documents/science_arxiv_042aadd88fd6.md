---
url: https://arxiv.org/abs/2611.18268v1
published: 2026-11-13T15:01:23+00:00
source: arxiv
domain: science
license: CC-BY-4.0
---

# Magnetic kink instability of jet-wind outflows. I. Static column configuration

We describe the results of computer simulations investigating the stability of an axisymmetric static equilibrium combining a highly magnetised ($\sigma=10^{3}$) central column and a mildly ($\sigma=0.1$) to weakly ($\sigma=0.001$) magnetised outer shell with a helical and mostly force-free magnetic field of constant pitch. The measured linear growth rates of the instability are in agreement with the maximum growth rate for a uniform density column with a force-free magnetic field of constant pitch obtained by Appl et al. (2000), being only a little bit higher. At the non-linear phase, the interface separating the central column and the outer shell develops the characteristic corkscrew shape, with the space inside and between the coils of the corkscrew filled by the shell plasma. In high-resolution runs, a secondary instability is seen as well. It has the form of helical protuberances of low-$\sigma$ plasma intruding inside the corkscrew coils. These appear to be aligned with the local magnetic field lines. We tentatively identify the secondary instability as the magnetic Rayleigh-Taylor instability. Overall, the results indicate that the current-driven kink instability may provide the baryon-loading of AGN jets suggested by the observations.

## 1 Introduction

It is now widely accepted that relativistic jets of Active Galactic Nuclei (AGN) are emerging from supermassive black holes and powered by their rotational energy via the Blandford-Znajek mechanism (Blandford and Znajek, 1977). The key advantage of this model over the accretion disk model is that the disk outflows are heavily-loaded with disk plasma and their terminal speed is only a fraction of the speed of light. This is in conflict with the observations showing that AGN jets can attain Lorentz factors as high as few tens (citations). In contrast, the outflows emerging from the black hole magnetosphere can have much higher magnetisation than the disk winds and hence may eventually reach much higher speeds. However, the potential terminal speed of the Blandford-Znajek jets is so high that this also creates a problem that needs to be resolved.

The magnetic field of the black hole magnetosphere acts as a shield protecting it from mixing with the plasma of the disk wind. Moreover, the plasma inside the magnetosphere is either pulled into the black hole when it is sufficiently close to the event horizon, or pushed out by its rotating magnetic field. This inflow-outflow nature of the plasma dynamics in the black hole magnetosphere implies that it is continuously losing its plasma, which must be replenished somehow. This can be achieved via in situ production of electron-positron pairs. The minimum number density of charged leptons in the magnetosphere, only just sufficient to provide the electric charge density demanded by the electric field of the force-free (FFDE) magnetosphere, is the Goldreich-Julian number density $n_{GJ}=\mn@boldsymbol{\nabla}\!\cdot\!\mn@boldsymbol{E}/4\pi e$, where $\mn@boldsymbol{E}$ is the electric field and $e$ is the electron’s electric charge. The efficiency of pair-production mechanisms is described by the multiplicity factor $\mu=n/n_{\tiny GJ}$, where $n$ is the actual number density of produced leptons.

Only two pair production mechanisms are found relevant for magnetospheres of AGN black holes. One involves pair cascades in the potential gaps opening in the magnetosphere due to the deficit of electric charges (Beskin et al., 1992; Hirotani and Okamoto, 1998). The unscreened electric field of the gap accelerates available leptons to energies exceeding the electron rest mass. They scatter the background soft photons produced by the accretion disk via the inverse Compton mechanism, delivering gamma rays capable to produce a pair via the $\gamma$-$\gamma$ interaction with other background soft photons. The produced leptons get accelerated too, and the cycle repeats again and again until the electric field is no longer strong enough to accelerate leptons. Recent studies show that this process is highly non-stationary (Crinquand et al., 2020, e.g. ). The multiplicity of produced electron-positron plasma is relatively low, with $\mu<100$ (Levinson and Rieger, 2011; Crinquand et al., 2020; Chen and Yuan, 2020), but this could be affected by the limitations of these simulations.

The second mechanism involves gamma rays produced outside of the magnetosphere. The mainstream model of this type considers gamma rays emitted by radiatively-inefficient accretion disc (Mościbrodzka et al., 2011; Wong et al., 2021). Due to their low radiative efficiency, the temperature of electrons near the inner edge can be very high, and they can produce sufficiently energetic gamma rays via multiple inverse Compton scattering. The pairs in the magnetosphere are produced via the $\gamma$-$\gamma$ interaction of these gamma rays with softer photons emitted by the disk. The multiplicity of produced pairs strongly depends on the accretion rate and may reach $\mu=100$ (Wong et al., 2021).

Recently, another promising version of the latter mechanism, where the pair-producing gamma rays are radiated during reconnection events in the magnetospheric current sheet (or rather magnetospheric accretion layer), has emerged following the discovery of such events in ideal GRMD simulations of magnetically-arrested accretion discs (Ripperda et al., 2022). Sufficiently large reconnection layers (of the size $\approx r_{g}$) may produce plasma with multiplicity ranging from the very large value $\mu=10^{10}$ in their immediate vicinity down to $\mu=10^{4}$ on the opposite to the reconnection layer side of the black hole (Ripperda et al., 2022; Kimura et al., 2022; Chen et al., 2023; Oikawa et al., 2026). The intermittent nature of the observed reconnection events may result in a lower time-averaged value of the multiplicity.

The predicted multiplicities can be used to estimate the plasma magnetisation $\sigma=B^{2}/4\pi nm_{e}c^{2}$ at the base of AGN jets. In the model of magnetically-arrested accretion, the strength of its poloidal component can be estimated as (see Appendix A)

$$B_{r}=7\times 10^{7}\,A_{2}\left(\dfrac{\dot{m}}{\eta_{-1}m_{b,9}}\right)^{1/2}\left(\dfrac{r}{r_{g}}\right)^{-2}\mbox{Gauss}\,,$$

where $\dot{m}=\dot{M}/\dot{M}_{E}$, $\dot{M}_{E}$ is the Eddington mass accretion rate, $m_{b}=M_{b}/M_{\odot}$, $r_{g}$ is the gravitational radius, and $A$ is the dimensionless parameter determined via computer simulations (Tchekhovskoy et al., 2011) and we apply the common astrophysical use of numerical indices $a_{k}=a/10^{k}$. The corresponding plasma magnetisation is

$$\sigma=10^{12}\frac{A_{2}}{a\mu_{5}}\left(\dfrac{\dot{m}\,m_{b,9}}{\eta_{-1}}\right)^{1/2}\left(\dfrac{r}{r_{g}}\right)^{-2}$$

(see Appendix A). Both estimates were derived assuming a radial poloidal magnetic field, which is suitable for the immediate vicinity of the black hole (up to a few $r_{g}$).

Equation (2) shows that even for the highest multiplicities predicted by the reconnection model, the plasma magnetisation at the base of the AGN jet exceeds unity by many orders of magnitude. This creates the conditions for jet acceleration to very large Lorentz factors via the magnetic collimation-acceleration mechanism (Vlahakis and Königl, 2004; Komissarov et al., 2007; Komissarov et al., 2009), where the Lorentz factor of an axisymmetric jet with a helical magnetic field increases in response to an increase in its collimation. This is in agreement with the VLBI observations of the best-studied AGN jet in the M87 galaxy, which show a parabolic jet shape and its acceleration up to the distance of 100 pc (Junor et al., 1999; Nakamura and Asada, 2013; Hada et al., 2013). There is some observational evidence of simultaneous increase in AGN jet collimation and acceleration up to the de-projected distance of $\approx 100\,$pc in the MOJAVE data (Homan et al., 2015),

The total energy flux of the jet can be estimated as $L_{j}=\rho_{j}\Gamma_{j}^{2}c^{3}(1+\sigma_{j})S_{j}$, where $\rho_{j}$, $\Gamma_{j}$, $\sigma_{j}$ and $S_{j}$ are the rest-mass density of jet plasma particles, its Lorentz factor, local magnetisation and cross-section area, respectively (the contribution of plasma thermal energy is ignored for the sake of simplicity. Similarly, the jet rest mass-energy flux is $\dot{M}_{j}=\rho_{j}\Gamma_{j}c^{3}$. In the absence of additional mass loading, both fluxes are conserved, leading to the result

$$\Gamma_{j}(1+\sigma_{j})=\Gamma_{0}(1+\sigma_{0})\,,$$

where $\Gamma_{0}\approx 1$ and $\sigma_{0}$ are the values at the jet base. As Poynting flux is converted into the jet kinetic energy, $\sigma_{j}$ drops, allowing the terminal Lorentz factor to reach values of the order of $\sigma_{0}$. In fact, the collimation-acceleration becomes very slow after $\sigma_{j}$ reaching unity (Lyubarsky, 2009; Komissarov et al., 2007; Komissarov et al., 2009), leading the terminal Lorentz factor

$$\Gamma_{t}\approx\sigma_{0}/2\,.$$

Using the magnetospheric $\sigma$ given by equation (2) as $\sigma_{0}$, one obtains $\Gamma_{t}$ that is many orders of magnitude above the observational estimates of the flow Lorentz factor in AGN jets, which give $\Gamma_{j}\lesssim 50$, clustering around $\Gamma\approx 10$ (Lister et al., 2009, e.g. ).

The magnetic collimation-acceleration is a rather slow process, so one may expect much lower Lorentz factors of the jets on the pc-scales, where VLBI observations reveal an increase of the apparent speed up to the de-projected distance of about $l_{j}=100\,$pc (Homan et al., 2015). For well-collimated (quasi-cylindrical) Poynting-dominated jets, the Lorentz factor of bulk motion is expected to grow like

$$\Gamma_{j}=\frac{r_{j}}{r_{lc}}\,,$$

where $r_{lc}$ is the light cylinder radius of the black hole (Beskin, 2010; Komissarov et al., 2009, e.g.). $\Gamma_{j}\propto r_{j}$ is also consistent with MOJAVE observations (Pushkarev et al., 2009). The half-opening angle of MOJAVE jets is about $\theta_{j}=1^{o}$, which corresponds to the jet radius $r_{j}=\theta_{i}l_{j}\approx 1\,$pc. For a maximally-rotating black hole ($a=1$), $r_{lc}=4r_{g}=4\times 10^{14}$cm for a black hole of the mass $M_{b}=10^{9}M_{\odot}$. Substituting these estimates into equation (5) yields $\Gamma_{j}=10^{4}$. Though much smaller than the terminal values given by equation (4), this is still well above the values deduced from the observations (Lister et al., 2009; Pushkarev et al., 2009). A more accurate modelling of Poynting-dominated jets, taking into account the curvature of magnetic field lines, by Levinson and Globus (2017) yields lower values than those suggested by equation (5). Yet the application of this model to the M87 jet still gives unacceptably high $\Gamma\approx 100$ at the location of the HST-1 knot, forcing the authors to conclude the magnetisation of the M87 jet is lower than expected.

In the numerical investigations of the magnetic collimation-acceleration mechanism by (Komissarov et al., 2007; Komissarov et al., 2009), the initial magnetisation of AGN and GRB jets was assumed to be $\sigma<20$ and $\sigma<1000$ respectively just to ensure that the asymptotic values of $\Gamma$ agree with the observational constraints. Such low initial values of $\sigma$ imply the existence of additional mass-loading mechanisms which vastly outperform the pair production in the black hole magnetospheres. Several candidates have already been discussed in application to AGN jets. They include a catastrophic pair-cascades in the jets via inverse-Compton scattering of background photons by ultra-relativistic electrons accelerated at shock waves or reconnection cites in the jet while still inside AGN (Blandford and Levinson, 1995; Levinson, 1996; Sikora et al., 1997), mass injection by stellar winds of stars that occupy the same volume as the jets (Komissarov, 1994), turbulent mass entrainment of external gas (Bicknell, 1984), and episodic mass-loading associated with magnetic flux eruptions of magnetically-arrested discs (Chow et al., 2026).

Inside AGN, the jets must be confined and collimated by the magnetised wind emerging from the accretion discs (Gracia et al., 2009; Porth and Fendt, 2010; Globus and Levinson, 2016). The self-collimation of non-relativistic magnetised winds via the hoop stress of the rotationally generated azimuthal component of the magnetic field is much more efficient compared to relativistic flows, where the strong electric field largely compensates the hoop-stress action. The planar geometry of the footpoints distribution of the disk’s magnetic field also promotes the field-line alignment with the rotational axis. At larger distances, where the wind speed exceeds the fast magnetosonic speed of its plasma, the jet collimation can also be facilitated via shock interaction with the wind (Globus and Levinson, 2016). Disk winds are a common factor of all recent GRMHD simulations of disk accretion onto black holes (Tchekhovskoy et al., 2011; Liska et al., 2020; Liska et al., 2022; Chatterjee and Narayan, 2022; Ripperda et al., 2022; Scepi et al., 2024, e.g. ). These winds can produce a strong torque on the accretion disk and extract a substantial fraction of its rotational energy. In the section originating close to the black hole, they can reach mildly-relativistic speeds $v_{w}\approx 0.2-0.5c$, similar to the speeds of ultra-fast outflows detected in some AGN (see Tombesi et al., 2010; Tombesi et al., 2014, and references therein). Their magnetisation is low, $\sigma\ll 1$, and their main mass carriers are protons. It has long been speculated that the interaction between the disk wind and the Poynting-dominated BZ jet from the black hole ultimately determines the properties of the jet-like outflows emerging from AGN (Blandford and Levinson, 1995, e.g. ).

Such interaction may be driven by fluid instabilities, of which the current-driven (CD) instabilities seem to be most important, given the high-strength wind’s and jet’s magnetic field. The CD kink mode is considered particularly promising, given the strong restructuring of the flow it leads to at the nonlinear phase. The helical geometry of the perturbation alone already suggests the possibility of interpenetration of the BZ jet and fast inner disk wind, leading to a slower resultant outflow. The great potential role of current-driven kink instability for converting Poynting flux into kinetic energy, via triggering magnetic reconnection and dissipation, was pointed out by Giannios and Spruit (2006), who used a simplified one-dimensional steady-state model to show the possibility of full conversion within $1000r_{g}$ from the black hole. This is an attractive alternative to the collimation-acceleration mechanism as it incorporates magnetic dissipation as a source of energy for the observed jet emission. However, to achieve the terminal Lorentz factors consistent with the observations, this model must either assume low initial magnetisation of the jet (like this is done in Komissarov et al. (2007)), or include some prescription for the jet mass-loading. It is quite possible that this mass-loading is also triggered by the kink instability.

The kink instability of magnetised jets has been already a subject of extensive theoretical analysis (Appl and Camenzind, 1992; Istomin and Pariev, 1994; Istomin and Pariev, 1996; Begelman, 1998; Lyubarskii, 1999; Appl et al., 2000; Narayan et al., 2009; Sobacchi et al., 2017, e.g.) and computer simulations (Mizuno et al., 2009; Mizuno et al., 2011; Mizuno et al., 2012; Mizuno et al., 2014; O’Neill et al., 2012; Anjiri et al., 2014; Bromberg and Tchekhovskoy, 2016; Tchekhovskoy and Bromberg, 2016; Singh et al., 2016; Bromberg et al., 2019; Bodo et al., 2020; Bodo et al., 2022; Musso et al., 2024, e.g.). However, none of these studies included the magnetised wind of the accretion disk in their models.

To fill this gap, we initiated a program of 3D computer simulations where we plan to explore the interaction between Poynting-dominated jets and kinetic-energy-dominated magnetised wind driven by the kink instability. Here we report the first outcome of this program, where we focus on a simpler problem involving a static high-$\sigma$ cylinder (corresponding to the BZ jet) surrounded by a much denser low-$\sigma$ static cylindrical shell (corresponding to the wind from the accretion disk). The simulations show that at its nonlinear phase, the kink-mode instability leads to significant interpenetration of the high-$\sigma$ and low-$\sigma$ plasmas. Moreover, it triggers a secondary instability of Rayleigh-Taylor type, which drives strong mixing between the two components.

Section 2 describes the initial equilibrium configuration. Section 3 describes the numerical method and the setup of computer simulations. Their results are presented in section 4. The limitations of this study and topics of future investigations are outlined in section 5. Appendix A describes basic results concerning the mass-loading of black hole magnetospheres via pair production. Appendix B.1 describes the dependence of solutions on the numerical resolution and the size of the computational domain.

In the rest of the paper, we employ the Lorentz-Heaviside, resulting in the disappearance of the speed of light and the geometric factor $4\pi$.

## 2 Equilibrium solution

The axisymmetric equilibrium solution used in this study describes a high-$\sigma$ inner cylinder inside a low-$\sigma$ cylindrical shell (see figure 1). In the rest of the paper, for the sake of brevity, we will refer to these two components as jet and wind. In cylindrical coordinates centred on the symmetry axis, it satisfies the force balance equation

$$\frac{d}{dr}(p+p_{m})+\frac{{{B}_{\phi}}^{2}}{r}=0,$$

where $p$ is the gas pressure and $p_{m}=(B_{z}^{2}+B_{\phi}^{2})/2$ is the magnetic pressure, and $B_{r}=0$. In the jet, the magnetic field is force-free and hence

$$\frac{d\bar{p}_{m}}{dr}+\frac{{\bar{B}_{\phi}}^{2}}{r}=0\,.$$

In this study, we employ the helical force-free magnetic field

$$\displaystyle\bar{B}_{z} \displaystyle=B_{0}\left(1+\left(\dfrac{r}{r_{c}}\right)^{2}\right)^{-1},$$

$$\displaystyle\bar{B}_{\phi} \displaystyle=\bar{B}_{z}\left(\dfrac{r}{r_{c}}\right),$$

with constant pitch parameter $P=r\bar{B}_{z}/\bar{B}_{\phi}=r_{c}$ (Appl et al., 2000). We will refer to $r_{c}$ as the jet core radius. At this radius, the azimuthal component of the magnetic field reaches its maximum value. According to the Kruskal-Shafranov criterion (Shafranov, 1956; Kruskal and Tuck, 1958; Bateman, 1978), this solution is unstable to kink modes with wavelength $\lambda>2\pi r_{c}$.

Figure 1: Schematic structure of the equilibrium model showing the high-$\sigma$ inner cylinder (red) and low-$\sigma$ outer shell (yellow), corresponding to the BZ jet and disk wind, respectively. Also shown are the smooth transition layer (orange) between the two components and the outer buffer zone (green) introduced for numerical reasons.

Table 1: Parameters of the simulations with mildly magnetised outer shell ($\sigma_{w}=0.1$). $r_{c}$ is the magnetic core radius, which equals to the uniform pitch of magnetic field lines; $L_{x}$, $L_{y}$, and $L_{z}$ are the lengths of the computational domain in the x, y, and z directions, respectively; $n_{x}$, $n_{y}$, and $n_{z}$ are the numbers of grid points in these directions; $L_{z}/2\pi r_{c}$ is the discriminant of the kink mode instability. According to the Kruskal-Shafranov criterion, it has to be above unity for instability.

| Model | $r_{c}$ | $L_{x}\!\times\!L_{y}\!\times\!L_{z}$ | $n_{x}\!\times\!n_{y}\!\times\!n_{z}$ | $L_{z}/2\pi r_{c}$ |
|---|---|---|---|---|
| $M_{1}$ | $1/6$ | $6\times 6\times 3$ | $540\times 540\times 270$ | 2.86 |
| $M_{2}$ | $1/4$ | $6\times 6\times 3$ | $540\times 540\times 270$ | 1.91 |
| $M_{3}$ | $1/3$ | $6\times 6\times 3$ | $540\times 540\times 270$ | 1.43 |
| $M_{4}$ | $1/2$ | $6\times 6\times 4$ | $540\times 540\times 360$ | 1.27 |

Figure 2: Initial equilibrium solutions. The plot shows the distributions of the axial $B_{z}$ and azimuthal $B_{\phi}$ components of the magnetic field, rest-mass plasma density $\rho$, thermal pressure $p$, temperature parameter $\epsilon=p/(\gamma-1)\rho$, plasma magnetisation $\beta=p/p_{m}$, plasma magnetisation $\sigma=B^{2}/w$, magnetic pitch $P$, and the amplitude of the initial velocity perturbation $A(r)$. The dotted, dashed-dotted, solid, and dashed lines represent the models $M_{1}$, $M_{2}$, $M_{3}$, and $M_{4}$, respectively. The background colouring shows the structural components of the solution as in figure 1.

In the wind, the gas pressure is no longer negligible, and so using a uniform pressure distribution for the whole domain is not reasonable. As a result, the force-free magnetic field is no longer justified. This is especially true for the transition layer between the jet and wind where a significant gradient of gas pressure is expected. To describe the deviation from the force-free magnetic field, we introduce the rescaling factor $f(r)$, such that

$$B_{r}=0,B_{z}=\sqrt{f}\bar{B}_{z},B_{\phi}=\sqrt{f}\bar{B}_{\phi}\,.$$

This way the magnetic field retains the pitch of the force-free field (8-9). Substituting these into the balance equation (6), one obtains the relation between the scaling factor and the gas pressure

$$\frac{dp}{dr}=-\bar{p}_{m}\frac{df}{dr},$$

where $\bar{p}_{m}$ is the magnetic pressure of the force-free field. In magnetised plasma, the relative dynamical importance of gas pressure is quantified via the magnetisation parameter $\beta=p/p_{m}$. In terms of $\beta(r)$, equation (11) reads

$$[(1+\beta)\bar{p}_{m}]\frac{df}{dr}+f\frac{d}{dr}\left(\beta\bar{p}_{m}\right)=0.$$

Given the function $\beta(r)$, this equation can be easily integrated to find the required scaling function $f(r)$ and then $p(r)=\beta(r)p_{m}(r)$.

To set a meaningful density distribution, it is convenient to start with prescribing the gas temperature parameter $\epsilon=p/(\gamma-1)\rho$ as a function of $r$, and then to compute $\rho(r)$ based on the distributions $p(r)$ and $\epsilon(r)$. The relativistic magnetisation parameter $\sigma$ is related to $\beta$ and $\epsilon$ as

$$\sigma=\frac{2(\gamma-1)}{\beta(\gamma+\epsilon^{-1})}\,,$$

where $\gamma$ is the ratio of specific heats.

The distributions of $\beta(r)$ and $\epsilon(r)$ in the jet and wind are chosen to be uniform and connected via a tanh transition layer, e.g.

$$\beta(r)=\frac{1}{2}(\beta_{\rm w}-\beta_{\rm j})\tanh\!\left(\frac{r-r_{t}}{\Delta r_{t}}\right)+\frac{1}{2}(\beta_{\rm w}+\beta_{\rm j})\,,$$

where $r_{t}$ is the location of the layer, $\Delta r_{t}$ is its characteristic thickness, and the suffixes $j$ and $w$ refer to the jet and wind, respectively.

Figure 3: Temporal evolution of the $E_{t},V_{r,max}$ and $\langle\hat{B}_{r}\rangle$ for the entire jet-wind region. The dotted, dashed dotted, solid, and dashed lines represent models $M_{1},M_{2},M_{3}$, and $M_{4}$, respectively.

Figure 4: Left panel: $\langle\hat{B}_{r}\rangle(t)$ for the jet region. Middle panel: $\langle\hat{B}_{r}\rangle(t)$ for the wind region. Right panel: Temporal evolution of $\langle\hat{B}_{r}\rangle(r)$ in the model $M_{3}$.

Table 2: Growth rate of the kink instability based on the $\langle\hat{B}_{r}\rangle$ parameter in the jet, wind, and the combined jet-wind regions. The last column shows the maximum growth rate predicted by equation (16).

| Model | jet $\Gamma_{g}$ | wind $\Gamma_{g}$ | total $\Gamma_{g}$ | max $\Gamma_{g}$ |
|---|---|---|---|---|
| $M_{1}$ | $0.84\pm 0.05$ | $0.67\pm 0.09$ | $0.68\pm 0.09$ | 0.80 |
| $M_{2}$ | $0.66\pm 0.05$ | $0.51\pm 0.07$ | $0.55\pm 0.06$ | 0.53 |
| $M_{3}$ | $0.51\pm 0.03$ | $0.41\pm 0.05$ | $0.44\pm 0.03$ | 0.40 |
| $M_{4}$ | $0.34\pm 0.01$ | $0.28\pm 0.03$ | $0.29\pm 0.01$ | 0.27 |

## 3 SIMULATION SETUP

The simulations were performed using the novel 3D RMHD code PERT, which utilised the splitting numerical scheme of Komissarov and Phillips (2024). It is parallelised using MPI, which allows it to run on CPU clusters. Its memory distribution model is adopted from the JANUS code Barkov et al. (2014). The computational grid is uniform Cartesian, with the z-axis aligned with the symmetry axis of the equilibrium solution. For most of the simulations, the computational domain is $(-3,3)$ in the x and y directions and $(0,3)$ in the z direction, with $540\times 540\times 270$ grid points. A few support simulations were carried out with lower resolution.

For the jet, the selected parameters are $\sigma_{j}=10^{3}$ and $\epsilon_{j}=10$, for which equation (13) yeilds $\beta_{j}\approx 5\times 10^{-4}$. For the mildly magnetised wind, we set $\sigma_{w}=0.1$ and $\beta_{w}=0.1$, for which equation (13) yeilds $\epsilon_{w}\approx 1.5\times 10^{-2}$. The values of $\sigma_{w}$ and $\beta_{w}$ are aligned with the wind parameters in the GRMHD simulations of MAD accretion disks by Anantua et al. (2024). They are derived from the figures 4 and 6 in this paper and are characteristic of the wind near the disk only. However, our main purpose here is just to combine a high-$\sigma$ jet with a low-$\sigma$ wind, and so the exact values of these parameters are not particularly important for the purpose.

For the weakly magnetised wind, $\epsilon_{w}=1$ and $\sigma_{w}=10^{-3}$. The corresponding value of the magnetisation parameter $\beta$ is $3\times 10^{2}$.

The radius of the transition layer $r_{t}=1.15$ and its thickness $\Delta r=0.05$. The amplitude parameter of the magnetic field $B_{0}=50$. The equation of state describes an ideal gas with the ratio of specific heats $\gamma=4/3$, both for the wind and jet plasmas.

At the z-boundaries, we employ periodic boundary conditions. The x and y-boundaries are a bit problematic because the Cartesian box does not accommodate the cylindrical symmetry of the problem. To mitigate this, the boundary region with $r>2.7$ is filled with cold $\epsilon\approx 5\times 10^{-3}$ and dense ($\sigma\approx 10^{-3}$) plasma. This creates a buffer which prevents the highly magnetised plasma from crossing the x and y boundaries, where the zero-gradient boundary conditions are used.

Following Mizuno et al. (2009), the equilibrium is perturbed via introducing the radial velocity

$$v_{r}=A(r)\cos(m\phi)\sin\left(kz\right),$$

where $A(r)=10^{-2}\exp(-r)$, $m=1$, and $k=2\pi/L_{z}$. Note that the periodic boundary conditions allow only the wavelengths $\lambda_{n}=L_{z}/n$, where $n\in{\cal N}$. With the exception of the model $M_{1}$, for which $n=2$ mode can also grow, in all other models only $n=1$ modes are unstable.

Figure 5: Evolution of the density iso-surface with $\rho=10^{-3/4}$, which separates the jet from the wind. The images show the solutions for models $M_{1},M_{2},M_{3},$ and $M_{4}$ ( from left to right ) at $t=8$, 20, 40, 60 and $100$ ( from top to bottom ). The lines are the magnetic field lines originating from the footpoints located just outside of the iso-surface in the $z=0$ plane, by about 4 cells.

Figure 6: Evolution of the density distribution. The top two rows show the $M_{1}$ model in the horizontal ( $z=1.5$ ) and vertical ($x=0$) mid-planes of the computational domain. The second two rows show the same for the $M_{3}$ model. In this and other similar plots of mid-plane slices, the lines show the tangent lines to the magnetic field vectors in the corresponding mid-plane. They are neither the real magnetic field lines, which are three-dimensional structures, nor their projections on this plane.

Figure 7: Shape of the circle $r=1$ subject to the kink perturbation $\Delta r=0.9\cos(\phi-\pi/2)$.

## 4 RESULTS

### 4.1 Mildly magnetised wind

This case was studied most rigorously, with the main suite of high-resolution simulations consisting of four models, which differ by the size of the force-free core $r_{c}$ of the initial equilibrium solution. They are denoted as $M_{1},M_{2},M_{3}$ and $M_{4}$, and their core radius $r_{c}=P$ equals to 1/6, 1/4, 1/3, and 1/2 respectively (see table 1 and figure 2). For all models, the Kruskal-Shafranov instability criterion $L_{z}>2\pi r_{c}$, where $L_{z}$ is the size of the computational domain in the z direction, is satisfied both in the jet and the wind zones (see table 1).

#### 4.1.1 Linear phase

Following Mizuno et al. (2009), the growth of kink instability is investigated by measuring (i) $E_{t}$, the kinetic energy of transverse motion normalised to the initial value of the magnetic energy, (ii) $V_{r,max}$, the maximum value of the radial velocity, and (iii) $\langle\hat{B}_{r}\rangle$, the rms value of $B_{r}/||\mn@boldsymbol{B}||$. The temporal evolution of these parameters obtained for the whole domain is shown in figure 3. For all three parameters, the data indicate a reduction of the growth rate with the magnetic core radius, in general agreement with the findings by Mizuno et al. (2009).

The highly inhomogeneous nature of the equilibrium solution, however, suggests that the instability may not develop at a single rate for the whole domain. The most suitable parameter for exploring this possibility seems to be $\langle\hat{B}_{r}\rangle$ as it directly reflects the distortion of the initial axisymmetric magnetic configuration. The left and middle panels of figure 4 show the evolution of this parameter inside the volumes corresponding in the initial solution to the jet and wind, respectively. The plots indicate the phase of exponential growth in both these regions. However, one can also see that in the jet region this phase gets established very quickly, whereas in the wind region it takes much longer to set in. As the result, there is a significant lag between the times for the instability to reach the same amplitude. To illustrate this further, the right panel of figure 4 shows the evolution of $\langle\hat{B}_{r}\rangle$ measured in eight cylindrical shells of equal width $\Delta r=1/3$ and increasing radius for the model $M_{3}$. One can see that by the time $t=8$, when $\langle\hat{B}_{r}\rangle$ has reached its saturation value near the z-axis, it is still very low in the wind zone. Moreover, it has hardly changed compared to the value induced by the initial perturbation. However, starting from $t\approx 8$, the value of $\langle\hat{B}_{r}\rangle$ in the wind zone begins to increase, and its spatial evolution is reminiscent of an outgoing wave.

Table 2 shows the linear growth rates based on the $\langle\hat{B}_{r}\rangle(t)$ data obtained for the jet, wind, and the whole domain using ordinary least-squares (OLS) regression. One can see that the growth rates are higher in the jet than in the wind, but not by much, thus reaffirming the conclusion that the main reason for the delayed development of the instability in the wind is its longer setting-in period. Figure 4 also shows that when the growth of the kink mode in the jet saturates, its growth rate in the wind slows down. This is particularly pronounced in the $M_{4}$ model, where $\langle\hat{B}_{r}\rangle(t)$ stops growing in the jet and its growth in the wind slows down at about the same time, $t\approx 20$.

Linear stability analysis of a static column with the force-free magnetic field given by equations (8,9) produced the maximum growth rate

$$\Gamma_{g}^{max}=0.133\frac{c_{a}}{r_{c}}\,,$$

where $c_{a}$ is the Alfvén speed given by the equation $c_{a}^{2}=B^{2}/(w+B^{2})=\sigma/(1+\sigma)$ (Appl et al., 2000). This growth rate is reached at $\lambda_{m}=8.43r_{c}$, which is only slightly higher than the marginal-stability value of $2\pi r_{c}$. The last column of table 2 shows the values of $\Gamma_{g}^{max}$ predicted by this equation for $c_{a}=1$ (the jet value). These are systematically lower, though not much lower, than those found in our simulations. The equilibrium solution explored in (Appl et al., 2000) is different from ours by extending to infinity in the radial direction, with an asymptotic boundary condition corresponding to outgoing sound waves. So some difference is expected.

Figure 8: The velocity field in the $M_{3}$ model before and after the development of the secondary instability. The left panel shows the solution at $t=30$ and the right one at $t=80$ in the horizontal mid-plane ( $z=1.5$ ). The length of the velocity arrows and their colour scale as $\log_{10}||\mn@boldsymbol{v}||$. The colour maps show the rest mass density $\rho$ on a logarithmic scale too.

Figure 9: Evolution gas pressure $p$ (top row), total pressure $p_{tot}=p+p_{m}$ (middle row), and the magnetisation $\sigma$ (bottom row) in the mid-plane $x=0$ for the $M_{3}$ model.

#### 4.1.2 Nonlinear phase

Fig. 5 shows the evolution of the density iso-surface with $\rho=10^{-3/4})$, which separates the jet and wind in the initial solutions, and the magnetic field lines at the non-linear phase of the kink instability. This value of $\rho$ corresponds to the separation layer between the jet and the wind zones in the initial solution (see figure 2). The footpoints of plotted magnetic field lines are located in the $z=0$ plane slightly outside of the iso-surface, by about 4 computational cells. Like in the previous studies, the iso-surface develops the characteristic of kink instability corkscrew shape. As a result, some of the magnetic foot-points end up inside the jet and become invisible in the plots, whereas others end up outside of it and hence describe the magnetic field of the wind. The radial size of the corkscrew increases with time until reaching the final relaxed state. This takes longer in models with larger core radius $r_{c}$.

The corkscrew shape signifies interpenetration of the jet and wind on the scale set by the wavelength of the kink mode. Early on, the separation surface is quite smooth. However, soon after its overall structure relaxes, it develops conspicuous ripples, which appear to be aligned with local magnetic field lines. These ripples, not seen in the simulations of Mizuno et al. (2009), suggest the development of a secondary instability on a smaller scale.

Figure 6 gives further information on the origin of the ripples by showing the evolution of the density distribution in the horizontal ($z=1.5$) and vertical ($x=0$) mid-planes of the computational domain. All four models exhibit qualitatively the same behaviour. At first, as the jet cross-section moves away from the initial symmetry axis (the point $x=y=0$ in the plots), it retains a smooth boundary but changes its shape from the original disk into something resembling lobes of kidney beans. In figure 6, this phase is represented by the $t=8$ images of the model $M_{1}$ and $t=20$ images of the model $M_{3}$. The kidney-bean structure is seen in every horizontal cross section of the solutions and hence is a characteristic of their global structure. Such structure has been seen in the simulations by Mizuno et al. (2009). Its origin can be explained if one extrapolates the effect of kink perturbation on the cross-section shape of the plasma column from linear to non-linear amplitudes. To illustrate this, figure 7 shows the line $r=r_{0}+\delta r\cos(\phi-\pi/2)$ for $r_{0}=1$ and $\delta r=0.9r_{0}$. The kidney-bean shape is manifest there.

As time progresses, the central protuberance of wind plasma responsible for the kidney-bean morphology grows in size and then spreads out via several distinct streams (fingers). In figure 6, these streams become prominent at $t=40$ for the model $M_{1}$, and at $t=60$ for the model $M_{3}$. The development of fingers coincides in time with the appearance of ripples of the density iso-surface seen in figure 5. In models $M_{1}$ and $M_{2}$, the fingers eventually stop growing in size and diffuse, leaving most of the ”kidney” lobe intact - compare the $M_{1}$ images at $t=60$ and $t=100$ in figure 5. However, in models $M_{3}$ and $M_{4}$, they are seen to penetrate and spread throughout the whole lobe via plumes and arc-like features – see the $M_{3}$ images at $t=100$ in figure 5.

Figure 8 illustrates the difference in the velocity field before ($t=30$) and after ($t=80$) the development of secondary instability in the $M_{3}$ model. At $t=30$, the wind plasma streams towards the symmetry axis ($x=y=0$) of the initial solution. This stream seems to produce the central protuberance, which turns the kidney-bean shape of the jet cross-section into a travel-pillow shape. This stream is driven by the tension of the wind’s magnetic field, which gets stretched by the kink of the jet column. In the jet, the velocity field is more complicated, with a pronounced vortical component. At $t=80$, the velocity field of the wind shows (i) the flow along the magnetic field lines winded round the jet, driven by the gas pressure, and (ii) deep penetration of the jet via four sub-streams originated from the original protuberance. This structure is repeated in other cross-sections of the domain, but its orientation changes following the corkscrew structure. So the 3D geometry of the penetrating streams is helical.

To provide further details, figure 9 shows the evolution of a few more fluid parameters in the model $M_{3}$. It is consistent with the above description of strong regular inflow of wind plasma at the nonlinear phase of the kink mode, its eventual deceleration about the z-axis, and the development of the secondary instability. The initial regular inflow of wind plasma is accompanied by its compression, which is manifest in the gas pressure distribution (top panel). The distribution of total pressure $p_{tot}=p+p_{m}$ develops a kink, but its amplitude is few times smaller than in the density distribution. The overall increase of $p_{tot}$ towards the z-axis implies that it is the magnetic tension force that drives the wind plasma towards the axis. The jet magnetisation increases locally by almost ten-fold during the kink phase. Its overall distribution becomes highly inhomogeneous after the development of the secondary instability. The magnetisation of plasma in dense RT-figures increases presumably due to numerical diffusion.

The secondary instability can be related to the growth of CD modes with $m>1$, triggered by the kink instability (Lery et al., 2000). However, the longitudinal wave number $k$ of these modes grows like $k=m/P$, and so for $m=4$ perturbation one would expect the longitudinal wavelength $\lambda\approx L_{z}/4$, which is inconsistent with the alignment of ripples with the magnetic field lines.

The emergence of mushroom-like plumes at the non-linear phase of the secondary instability hints that it could be the magnetic Rayleigh-Taylor instability (Chandrasekhar, 1961; Jun et al., 1995; Teja Kalluri and Hillier, 2025, e.g.). When the jet develops its corkscrew shape, the wind plasma gets pulled by the magnetic forces into the vacated space inside the jet coil. Then the initially rapid coil expansion slows down, and the interface between the jet and the wind plasma decelerates. In the frame of the interface, the fluids on both sides of the interface are subject to the inertial force equivalent to gravity, with the gravitational acceleration vector $\mn@boldsymbol{g}$ pointing radially outwards. On the inner side of the coil, this is equivalent to heavy fluid being placed on top of the light fluid, which is a Rayleigh-Taylor unstable configuration, whereas on the outer side of the coil it is the other way around. This interpretation is consistent with the observed secondary instability developing predominantly on the inner side of the coil and mostly during the late phase of the coil expansion. One may also expect to see this instability on the outer side of the coil at the early time when its expansion is accelerated. Although some evidence of it is seen in the simulations ( for example, in the images of figure 6 for the model $M_{3}$ at $t=20$ ), but it never reaches such a large amplitude as on the inner side. The difference may be connected to the different shapes of the interface on the inner and outer sides of the coil.

Figure 10: Temporal evolution of $\langle\sigma\rangle$ in the entire jet-wind region.

Figure 11: Evolution of the density iso-surface separating the jet from the wind in the modified $M_{3}$ model with weakly magnetised wind ($\epsilon_{w}=1$ and $\sigma_{w}=0.001$). The lines show the magnetic field with footpoints located in the plane $z=0$ just outside of the iso-surface.

Figure 12: Evolution of the density distribution for the modified $M_{3}$ model with weakly magnetised wind. The top and bottom rows show the horizontal ( $z=1.5$ ) and the vertical ($x=0$) mid-planes of the computational domain, respectively. The lines are tangent to the plane’s magnetic field vectors.

Figure 13: Evolution of the $\sigma$ distribution in mid-plane $x=0$ for the modified $M_{3}$ model with weakly magnetised wind.

Given the highly inhomogeneous structure of the configuration reached by the end of the simulations, it is not clear how to quantify its overall magnetisation in a meaningful way. One option is to employ $\langle\sigma\rangle=\langle B^{2}\rangle/\langle w\rangle$, where $\langle B^{2}\rangle$ and $\langle w\rangle$ are volume-averaged values. Figure 10 shows the evolution of this parameter, with the integration being carried out over the space occupied by the jet and wind in the initial solution. This selection of the integration volume looks reasonable as it reflects the size of the interpenetration seen in the simulations. Obviously, one would not expect this parameter to change by more than a factor of few compared to its initial value, and it does not. Ultimately, the low value of $\langle\sigma\rangle$ is determined by the large mass of the wind plasma involved in the interpenetration.

### 4.2 Weakly magnetised wind

The results presented above indicate that the magnetic field of the wind is an important factor in the nonlinear dynamics of the kink instability in the models explored there. To confirm this, we ran an additional model where the wind magnetic field is much weaker and the jet is confined largely by the wind thermal pressure. As a reference, we used the $M_{3}$ model with the wind temperature increased to $\epsilon_{w}=1$ and its magnetisation reduced to $\sigma_{w}=10^{-3}$. In addition, there was no buffer zone at the boundaries of the computational domain. The size of the domain and resolution are the same as in the $M_{3}$ model.

Since the magnetic acceleration of non-relativistic flows is much more efficient, the electromagnetic energy of the wind (its Poynting flux) can be converted into kinetic energy much more rapidly than in the jet. This kinetic energy can be dissipated into thermal energy by shock waves, creating hot plasma confining the BZ jet (Globus and Levinson, 2016, e.g. ). Thus, this problem may be quite relevant for AGN jets as well.

Figure 11 shows the evolution of the density iso-surface separating the wind from the jet as well as the magnetic field lines just outside of this surface. Like in the original $M_{3}$ model, one can see the coiling of the jet and the development of ripples on its surface. However, on a much lower amplitude now. Moreover, the ripples disappear completely by $t=100$.

Figure 14: Evolution of the mean magnetisation $\langle\sigma\rangle$ in the jet for the modified $M_{3}$ model with weakly magnetised wind.

Figure 12 shows the evolution of mass density distribution in this model. It exhibits many of the features seen in the models with mildly magnetised winds, but with a reduced amplitude. In particular, one can see the development of the kidney bean morphology for the jet cross-section, the emergence of the central protuberance, and the onset of the secondary instability. However, the interpenetration of the jet and wind plasmas seen in the $M_{3}$ model seems to have been replaced by a more one-sided process, where the wind plasma penetrates the jet. There is no compression of the wind plasma, attributed in the mildly magnetised case to the hoop stress of the wind’s magnetic field. Instead, the density of the wind plasma entering the jet is significantly lower, indicating the action of numerical diffusion. By the end of the simulation ($t=100$), the solution seems to have reached a relaxed state. Due to the much weaker secondary instability, the mixing of the jet and wind plasma inside the jet is not so efficient as in the $M_{3}$ model, and the jet coil retains more-or-less regular structure in this relaxed state.

Figure 13 shows the evolution of the $\sigma$ distribution in the $x=0$ mid-plane of the domain. By the end of the simulations, the jet coil remains highly magnetised, but the space between the coils has $\sigma\gtrsim 1$. Figure 14 shows the evolution of $\langle\sigma\rangle$ in the volume occupied by the jet in the initial solution. Soon after the end of the linear phase of the instability, it drops from the initial value of $10^{3}$ down to $\approx 20$ and then exhibits damped oscillations, finally relaxing to $\langle\sigma\rangle\approx 10$. This suggests that the initial coiling of the jet, accompanied by the inflow of the wind plasma into the space between coils, is the main factor in the reduction of its mean magnetisation. However, the large gradient seen at the boundary of the jet in figure 13 indicates that the numerical diffusion makes a big impact on the ultimate magnetisation distribution in this solution too.

## 5 Discussion

Our study shows that the development of kink instability of a highly-magnetised light jet surrounded by a dense weakly-magnetised wind of the accretion disk may result in highly efficient mass-loading of the jet. Moreover, in the static problem explored in this study, the mass-loading is too strong, as the mean $\langle\sigma\rangle$ of the mixed relaxed state is lower than unity.

Another interesting result of this study is the discovery of secondary instability which enhances the mixing of wind and jet plasma, initially produced via the coiling of the jet. It is possible that this is only ”the tip of an iceberg”, and higher resolution simulations will reveal more secondary small-scale instabilities which are dumped in our simulations by numerical viscosity, diffusion, and resistivity.

Obviously, the static column model is a gross simplification of the much richer astrophysical problem.

The lack of relative motion between the jet and wind is probably its most drastic simplification. As the kink instability produces the corkscrew structure of the jet, it begins acting as sort of a piston driving waves into the wind. With its speed being very close to the speed of light and hence exceeding the fast magnetosonic speed of the wind’s plasma, these waves are likely to be shocks, pushing the wind plasma away from the jet. This may strongly reduce the jet mass loading below what is seen in the static column simulation. Moreover, since the wind plasma is only weakly magnetised, these shocks may accelerate a fraction of wind electrons to relativistic speeds via the diffusive shock-acceleration mechanism. This leads quite naturally to enhanced synchrotron that may explain the observed limb-brightening of the ANG jets on sub-pc scale (Walker et al., 2018; Janssen et al., 2021; Park et al., 2024).

The relativistic motion of the jet may reduce the observed growth rate of the instabilities via the time dilation effect. However, it has been argued that for the kink instability it is not the Lorentz factor of the jet what is important, but the Lorentz factor corresponding to the group speed of the kink mode (Lyubarskii, 1999). With the wind moving at a much slower speed than the jet, the group speed of the kink mode may move at an intermediate speed, thus mitigating the relativistic time dilation effect.

We also did not take into account the rotation of magnetic field lines. This rotation induces the electric field $E_{r}=\Omega rB_{z}/c$ and the radial electrostatic force, which changes the equilibrium solution. As a result, the Kruskal-Shafranov stability criterion no longer applies. Instead, $B_{z}(r)$ must be a decreasing function for the kink instability to exist (Lyubarskii, 1999), and its growth rate depends on the rate of this decrease.

We considered only the case of constant magnetic pitch, whereas the jet and wind magnetic fields may have rather different pitches.

The observed radius of AGN jets grows with the distance from the black hole (Nakamura and Asada, 2013; Hada et al., 2013, e.g. ). It is known that such radial expansion can strongly reduce the growth rate of jet instabilities (Hardee, 1982; Porth and Komissarov, 2015, e.g.).

Given all these limitations of our current study, much more has to be done before a definitive conclusion on the role of CD kink instability in mass-loading of AGN jets can be made.

## 6 Conclusion

As the first step in a series of numerical simulations aimed at studying the current-driven kink instability of the black-hole jet collimated by the wind of the accretion disk, we investigated the stability of a simplified axisymmetric static equilibrium combining a highly magnetised ($\sigma=10^{3}$) central column and a moderately ($\sigma=10^{-1}$) of weakly ($\sigma=10^{-3}$) magnetised outer shell in a periodic box. The stability condition for this equilibrium is given by the Kruskal-Shafranov criterion on the magnetic pitch. The study is limited to the case of constant pitch only. Inside the column and in the outer shell, the magnetic field is force-free, but the gas pressure gradient supports the equilibrium in the transition layer between the two. The measured linear growth rates of the instability are in agreement with the maximum growth rate for a uniform density column with a force-free magnetic field of constant pitch obtained by Appl et al. (2000), being only a little bit higher. At the non-linear phase, the interface separating the central column and the outer shell develops the characteristic corkscrew shape, with the space inside and between the coils of the corkscrew filled by the shell plasma. In high-resolution runs, a secondary instability is seen as well. It has the form of helical protuberances of the low-$\sigma$ plasma intruding inside the corkscrew coils. They appear to be aligned with the local magnetic field lines. We tentatively identify the secondary instability as the magnetic Rayleigh-Taylor instability. Overall, the results indicate that the CD kink instability may provide the baryon-loading of AGN jets, which is strongly hinted by their observed properties.

## Acknowledgements

The simulations were carried out on the CPU cluster of the AIRE High-Performance Computing facility of Leeds University. K.Kumar is supported by the Science and Technology Facilities Council (STFC) via a postgraduate research studentship.

## Data Availability

The 3D simulation data underlying this article can be provided upon reasonable request.

## Appendix A Magnetisation of black hole magnetospheres

For the purpose of order of magnitude estimating the black hole magnetic field and its plasma magnetisation, one may ignore the many complications introduced by the non-Euclidean geometry of the space around black holes. The only general relativistic results used below are the existence of the gravitational radius, the constraint on the rotation rate of black holes, and its relation to the angular velocity of the black hole magnetosphere. The main benefit of this approximation is the simplicity of the outcome.

He we assume that the disk accretion onto the black hole occurs in the magnetically-arrested regime. The starting point is the relation between the magnetic flux penetrating the black hole horizon $\Phi_{b}$ and the accretion rate $\dot{M}$, and the black hole mass $M_{b}$ suggested by GRMHD simulations,

$$\Phi_{b}=A_{\Phi}(\dot{M}c)^{1/2}r_{g}\,,$$

$r_{g}=GM_{b}/c^{2}$ is the gravitational radius for a black hole of mass $M_{b}$, and $A_{\Phi}\simeq 100$ is a constant numerical factor found in the simulations (Tchekhovskoy et al., 2011). The accretion rate is normally measured in units of the Eddington mass rate

$$\dot{M}_{E}=\frac{L_{E}}{\eta c^{2}}\,,$$

where

$$L_{E}=L_{E,\odot}\frac{M}{M_{\odot}}\mbox{erg}/s\,,$$

is the Eddington luminosity, $\eta$ is the radiative efficiency of accretion disk, and $L_{E,\odot}=1.3\times 10^{38}\mbox{erg}/\mbox{s}$ is the Eddington luminosity for a solar-mass central object.

Up to few $r_{g}$, the poloidal magnetic field in the magnetosphere is almost radial (Ripperda et al., 2022, e.g. ), and so its strength can be estimated as

$$B_{r}=\Phi_{b}/S_{h}(r)\,,$$

where $S_{h}(r)$ is the surface area of the hemisphere of radius $r$, for which we use the Euclidean formula $S_{h}=2\pi r^{2}$. This yields

$$B_{r}=C_{B}\,A_{\Phi}\left(\dfrac{\dot{m}}{\eta m_{b}}\right)^{1/2}\left(\dfrac{r}{r_{g}}\right)^{-2}\mbox{Gauss}\,,$$

where

$$C_{B}=\frac{1}{4\pi}\left(\dfrac{L_{E,\odot}}{c}\right)^{1/2}\frac{c^{2}}{GM_{\odot}}=7\times 10^{7}\mbox{Gauss}\,,$$

$\dot{m}=\dot{M}/\dot{M}_{E}$ and $m_{b}=M_{b}/M_{\odot}$.

In a steady-state force-free magnetosphere rotating with the angular velocity $\Omega$, the electric field

$$\mn@boldsymbol{E}=-\frac{\mn@boldsymbol{v}\!\times\!\mn@boldsymbol{B}}{c}=\frac{\Omega\varpi B_{r}}{c}\mn@boldsymbol{e}_{\theta}\,.$$

Here $\{r,\theta,\phi\}$ are Boyer-Lindquist coordinates of black-hole space, treated as normal spherical coordinates of Euclidean space, and $\varpi=r\sin\theta$ is the cylindrical radius. The electric charge density required to sustain this electric field is

$$q=\mn@boldsymbol{\nabla}\!\cdot\!\mn@boldsymbol{\mn@boldsymbol{E}}/4\pi=\frac{1}{4\pi}\frac{\Omega B_{r}}{c}\sin\theta\,.$$

The corresponding number density of leptons is the Goldreich-Julian number density $n_{GJ}=|q/e|$, where $e$ is the electron charge. As a rule, the pair-production in potential gaps overproduces pairs, leading to the number density $n=\mu n_{GJ}$, where $\mu$ is called the multiplicity factor.

For the split-monopole (monopole) force-free magnetosphere of a rotating black hole,

$$\Omega\approx\frac{\Omega_{b}}{2}\,,$$

(Blandford and Znajek, 1977; Komissarov, 2001; Tchekhovskoy et al., 2010, e.g.) where

$$\Omega_{b}=\frac{c}{r_{g}}\frac{a}{r_{+}^{2}+a^{2}}\approx\frac{c}{r_{g}}a$$

is the angular velocity of the black hole, $r_{+}=1+\sqrt{1-a^{2}}$ is the radius of the outer event horizon in units of $r_{g}$, and $a\in(-1,1)$ is the standard dimensionless spin parameter describing the constraints imposed on the rotation rate by General Relativity.

Once the number density $n$ of leptons is known, the magnetisation parameter of the magnetosphere can be estimated via

$$\sigma=\frac{B_{r}^{2}}{4\pi nm_{e}c^{2}}\,,$$

where $m_{e}$ is the electron mass. Straightforward calculation yields

$$\sigma=C_{\sigma}\,\frac{A_{\Phi}}{a\mu}\left(\dfrac{\dot{m}\,m_{b}}{\eta}\right)^{1/2}\left(\dfrac{r}{r_{g}}\right)^{-2}\,,$$

where

$$C_{\sigma}=\frac{1}{4\pi}\left(\dfrac{L_{E,\odot}}{c}\right)^{1/2}\left(\dfrac{e}{m_{e}c^{2}}\right)=3\times 10^{9}\,.$$

## Appendix B Test runs

Figure 15: Temporal evolution of the perturbation-amplitude parameters $E_{t}$, $V_{r,max}$ and $\langle\hat{B}_{r}\rangle$ for the entire jet-wind region.

Figure 16: Evolution of the rest-mass density ($\rho$) distribution in the $z=1.5$ mid-plane for the test models $T_{1}$-$T_{5}$ (top to bottom). Arrows show the direction of magnetic field lines in this plane.

Figure 17: The density distribution and velocity field in the $M_{3}$ model with extended computational domain. The image shows the solution in the mid-plane $z=1.5$.

### B.1 Convergency test

To study the effect of numerical resolution on the linear growth rate and nonlinear development of the CD kink instability, we selected the initial equilibrium solution $M_{3}$ and ran a series of simulations with progressively increasing numerical resolution. The test runs are named as $T_{k}$, $k=1\dots 5$, with the number of grid cells per jet radius $n_{k}=9,15,24,36,57$ respectively (For the $M_{3}$ run, it is 90 cells per jet radius). Since PERT is third-order accurate, the truncation error reduces as $n_{k}^{-3}$. Thus, it is $10^{-3}$ smaller in the $T_{6}$ ($M_{3}$) run compared to the $T_{1}$ run.

Figure 15 shows the temporal evolution of the perturbation-amplitude parameters $E_{t}$, $V_{r,max}$ and $\langle\hat{B}_{r}\rangle$ evaluated over the entire jet-wind region. In the lower resolution models, the initial equilibrium is not sustainable. This explains the rapid increase of $E_{t}$ at the very beginning of the simulations in the models $T_{1}$ and $T_{2}$. Starting from $T_{3}$, the linear growth rates of the instability are quite close to those obtained in the $M_{3}$ model. At the nonlinear phase, the amplitudes generally reduce with the resolution, although this is no longer true for the $E_{t}$ parameter starting from $T_{3}$. The nonlinear phase is reached at more or less the same time in all models starting from $T_{2}$.

Figure 16 shows the evolution of the rest-mass density distribution in the midplane $z=1.5$ for the test models. Qualitatively, the evolution is similar in all models, exhibiting the kidney-bean shape of the jet cross-section and its shift in the positive y direction. However, the density contrast between the jet and wind is strongly reduced in the lowest resolution models $T_{1}$ and $T_{2}$, as well as the jet size. The secondary instability is suppressed in the $T_{1}$-$T_{3}$ models, although some hints of the instability can be seen in the t=100 image of $T_{2}$. Interestingly, in terms of the density distribution at $t=100$, the $T_{5}$ (and the main $M_{3}$) model is closer to $T_{1}$ than $T_{3}$ and $T_{4}$. However, in $T_{5}$ the disappearance of the low density jet region is caused by the interpenetration of jet and wind plasma driven by the secondary instability, whereas in the $T_{1}$ models it is caused by the numerical diffusion.

### B.2 Effect of the domain size

As one can in the figures 5 and 6, the jet coil produced via the current-driven kink instability comes rather close to the x and y-boundaries of the computational domain, rising questions about the potential influence of the boundary conditions on the nonlinear development of the instability. In particular, the images suggest that the tightness of the domain may have been responsible for the lack of further expansion of the coil, starting from about $t=40$. To explore this issue, we ran test simulations for a model with the same parameters as the M3 model, but twice the size of the computational domain in x and y directions. To reduce the computational cost, the resolution was reduced to 45 cells per jet radius. This is half the resolution of the M3 run proper, and is between the resolutions of the T4 and T5 models.

At the nonlinear phase, the solution exhibits the same features as the main $M_{3}$ model, and in most respects is not much different from it. Figure 17 shows the density distribution and the velocity field at $t=30,80$. It can be compared against the $M_{3}$ solution at the same times shown in figure 8. One can see that the overall structure is the same in both figures and that the displacement of the jet cross-section along the y-axis is almost the same. One new feature, not seen in the $M_{3}$ simulations, is the development of the envelope of compressed wind plasma around the jet. The entropy jump at the outer edge of the envelope indicates that the edge is an outgoing shock wave.

Based on this test, we conclude the boundaries of the computational domain in the main suite of the simulations for the mildly magnetised wind do have an effect on the solutions, but only a relatively small one.
