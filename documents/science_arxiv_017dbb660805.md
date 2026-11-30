---
url: https://arxiv.org/abs/2611.27527v1
published: 2026-11-20T12:25:44+00:00
source: arxiv
domain: science
license: CC-BY-4.0
---

# Modelling scintillation in Fast Radio Bursts

Context. Fast radio bursts (FRBs) are bright, millisecond-duration radio transients observed at extragalactic distances. Propagation through inhomogeneities in the ionised medium produces scintillation, observed as frequency-dependent intensity variations in their spectra, with bright patches that are called scintles. The characteristic scintillation bandwidth, $\nu_{s}$, can probe scattering material along the line of sight. However, measuring this characteristic scale can be challenging when the available observing bandwidth of the burst spectra contains only a limited number of scintles.

Aims. We investigate the uncertainties associated with recovering $\nu_{s}$ from frequency autocorrelation functions (ACFs) under finite-bandwidth conditions. In particular, we examine the recovery of $\nu_{s}$ from individual ACFs and investigate whether averaging multiple independent ACFs can provide a more robust measurement.

Methods. Using simulations as a controlled framework, we reproduce observational conditions to investigate the modelling of scintillation in ACFs and the associated measurement uncertainties. We use these simulations to test the finite scintle error (FSE) prescription and assess its applicability to real observations. We then test the resulting modelling framework on Effelsberg Ultra Broad Band receiver observations of the repeating FRB 20240114A.

Results. We find that, as the number of scintles decreases, individual ACFs develop prominent fluctuations, or "wiggles" at outer frequency lags, that deviate from the expected Lorentzian profile. This results in increased scatter in the recovered $\nu_{s}$ and a less reliable FSE prescription. Averaging multiple independent ACFs mitigates these effects and improves the recovery of $\nu_{s}$, particularly in the low-scintle regime.

Conclusions. Our results provide a practical framework for ACF modelling and uncertainty estimation in FRBs. For individual bursts, the FSE is effective with sufficient scintles; we find $\eta=0.055$ more suitable for FRB analysis and update the FSE accordingly. For repeaters, instead, averaging multiple ACFs and bootstrap resampling improve the recovery and uncertainty estimation of $\nu_{s}$.

## 1 Introduction

Fast radio bursts (FRBs) are energetic, millisecond-duration radio transients. Since their first discovery (Lorimer et al. 2007), thousands of FRBs continue to be detected in large-scale radio surveys (e.g. CHIME/FRB Collaboration et al. (2026)). These sources are of particular interest due to their extragalactic origin, the coherent nature of their emission, and the still-uncertain physical mechanism responsible for their production (Petroff et al. 2019). Among the proposed progenitor models, magnetars currently represent the most promising candidates. This interpretation is supported by the detection of FRB-like radio bursts associated with Galactic magnetars SGR 1935+2154 (CHIME/FRB Collaboration et al. 2019; Bochenek et al. 2020) and later 1E 1547.0-5408 (Lower et al. 2026). Observational campaigns have successfully localised several FRBs to their host galaxies (e.g. Bannister et al. (2019)), extending to cosmological distances (Caleb et al. 2025).

FRBs are commonly classified into repeating and apparently non-repeating (one-off) sources. The discovery of repeated bursts from FRB 20121102A (Spitler et al. 2016) established the existence of a repeating FRB class, suggesting that the observed diversity of FRB activity may arise from different progenitor channels. Beyond their origin, FRBs serve as powerful cosmic probes of the intervening baryonic matter, allowing constraints on the ionised, magnetised, and turbulent plasma along lines of sight (Walters et al. 2018; Macquart et al. 2020).

During their journey across gigaparsec scales, FRBs traverse multiple plasma environments, including the interstellar medium (ISM) and circumgalactic medium (CGM) of the host galaxy, the intergalactic medium (IGM) and any intervening structures. They then pass through the Milky Way’s halo and ISM before they reach the detector via the interplanetary medium of the Solar System (Macquart and Koay 2013; Ocker et al. 2021). FRB signals, therefore, interact with free electrons along the line of sight and as a consequence they undergo dispersion and multipath propagation.

Small-scale inhomogeneities in the plasma density act as scattering screens, inducing multipath propagation that leads to temporal broadening, angular broadening, and interference patterns in the signal, known as diffractive scintillation (Rickett 1990; Lorimer and Kramer 2004). Studying scintillation in FRBs provides a unique view on both the emission mechanism and the local plasma environment.

The paper is organized as follows. In Section 2, we discuss scintillation in FRBs and we describe the scintillation analysis pipeline. In Section 3, we present the observational data, including the datasets used, the burst extraction procedure, and the data-processing steps. In Section 4, we describe the simulations, detailing the creation of synthetic data and the application of the analysis pipeline to the simulated datasets. In Section 5, we present the results and discuss their physical interpretation. In Section 6, we summarize our conclusions.

## 2 Scintillation in FRBs

The propagation of FRBs through the ionized interstellar medium can imprint characteristic signatures on their emission, including temporal broadening and scintillation. Temporal broadening is characterised by the scattering timescale, $\tau_{\mathrm{s}}$, which increases at lower frequencies, $\tau_{\mathrm{s}}\propto\nu^{-\alpha}$, while scintillation produces frequency-dependent intensity variations, generating the so called "scintles”, with a characteristic decorrelation bandwidth, $\nu_{s}$, which grows with frequency, $\nu_{s}\propto\nu^{\alpha}$. For Gaussian plasma density fluctuations, the index $\alpha$ is typically close to 4.4, as expected for Kolmogorov turbulence. The parameters $\tau_{\mathrm{s}}$ and $\nu_{s}$ are inversely related (Cordes and Rickett 1998); when the observed scintillation bandwidth and pulse broadening arise from the same scattering medium, they satisfy the relation $2\pi\,\nu_{s}\,\tau_{d}=C$, with $C$ in the range 0.5–2 (Cordes and Rickett 1998; Lambert and Rickett 1999). For FRBs, in the presence of multiple scattering regions, the scintillation bandwidth generally traces Galactic scattering, while the observed pulse broadening may instead arise from scattering beyond the Milky Way, most likely within the FRB host galaxy (Masui et al. 2015; Gajjar et al. 2018; Sammons et al. 2023).

In practice, $\nu_{s}$ is commonly estimated by modelling the frequency autocorrelation function (ACF) of the burst spectrum. For a localised (thin) scattering screen that produces an approximately homogeneous scintillation pattern across the observing band, the ACF is well described by a Lorentzian function, whose half-width at half-maximum (HWHM) provides an estimate of $\nu_{s}$ (Rickett 1990). When multiple scattering screens are present, additional Lorentzian components are required (Pradeep E. T. et al. 2025), e.g. Nimmo et al. (2025) used a double Lorentzian fit to best model the ACF of FRB 20221022A identifying one coherent scintillation scale associated with the Milky Way and one with the host galaxy.

Hence, the scintillation bandwidth is a key observable for studying the plasma through which an FRB signal propagates. By measuring $\nu_{s}$, we can constrain the strength and location of the scattering screens along the line of sight, helping to characterise the turbulent ionized interstellar medium and the local environments of FRBs. Accurate measurements of $\nu_{s}$ are therefore essential for interpreting scintillation observations.

Another observable commonly used in scintillation studies is the modulation index, $m$, defined as the standard deviation of the intensity normalised by its mean, which provides a simple measure of the strength of the intensity fluctuations (Rickett 1990). Thus, $m\sim 0$ corresponds to little or no intensity modulation, while $m\sim 1$ indicates strong fluctuations. For fully developed diffractive scintillation from a single scattering screen, $m$ is expected to approach unity. More complex propagation, including contributions from multiple scattering screens, can modify the intensity statistics and produce modulation indices either below or above unity.

While classical scintillation analysis is effective when scintillation features are densely and uniformly distributed across the observing band, FRB spectra often exhibit isolated scintles. This complicates the interpretation of the frequency ACF and can lead to poorly constrained estimates of $\nu_{s}$ when relying on single bursts. In the case of pulsars, where many pulses are typically available and can be averaged together, the classical approach provides robust measurements of $\nu_{s}$ (Turner et al. 2024). In contrast, analyses of FRBs, particularly one-off sources, lack this averaging capability. Instead, analyses of repeating FRBs can provide more reliable constraints by combining multiple bursts, smoothing out spectral variations.

In this work, we investigate the challenges associated with modelling frequency ACFs in the presence of isolated scintles in FRB spectra. We aim to assess the uncertainties introduced by standard fitting procedures by comparing simulated and observational data, with the goal of quantifying error ranges and evaluating potential improvements in future analyses.

The observational dataset consists of FRB 20240114A, a repeating source that underwent a period of intense burst activity. We make use of the available bursts detected with the Effelsberg-100 m radio telescope (Eppel et al. 2025; Limaye et al. 2026) to study its scintillation properties and to highlight the limitations of conventional modelling approaches when applied to band limited FRB spectra. In the following subsections, we summarize the methodology employed and the associated limitations of standard ACF-based techniques.

Figure 1: Comparison of the frequency ACFs computed from the on- and off-burst regions of a representative FRB 20240114A burst observed with the Effelsberg UBB receiver (in Band 1, 1290–1939 MHz), after applying the bandpass normalization. The on-burst ACF shows the characteristic wiggles at larger frequency lags, while these structures are absent from the off-burst ACF, indicating that they are unlikely to originate from residual instrumental structure associated with the receiver backend.

### 2.1 Irregular scintillation structures

FRB spectra that are band-limited may contain only a few bright scintles, leading to deviations from the expected ACF shape and characteristic "wiggles" across frequency lags. An example is shown in Fig 1, where these structures are clearly visible in the on-burst ACF. These features cause the ACF to deviate from the smooth Lorentzian shape expected for more uniform scintillation.

For example, similar behaviour was reported by Levkov et al. (2022) for FRB 20121102A, where oscillations and secondary peaks were observed in the frequency ACF. While scintillation alone is generally expected to produce a smooth decrease of the ACF with frequency lag, they suggested that the observed secondary maxima could arise from additional propagation effects, such as plasma or diffractive lensing, although an intrinsic origin related to the burst emission could not be ruled out. In particular, they interpreted the oscillatory structure as possible interference between two propagation paths, or images. However, scattering by plasma structures can produce a much larger number of images (Simard and Pen 2018). In our simulations, we also find oscillations and secondary peaks in the ACF, despite not including a specific two-image configuration. This suggests that such features are not unique to two-path interference and can also arise from other effects, such as the finite-bandwidth of the spectra. Similar structures are also observed in the ACFs of FRB 20240114A.

These considerations motivate several important questions. How much of the irregular structure in the ACF should be considered physically meaningful and included in the scintillation modelling? Or should the analysis focus on the central region, where the decorrelation bandwidth is most clearly defined and the irregular structure is less prominent?

In the next subsection, we describe the fitting strategy adopted in our pipeline. Starting from the standard Lorentzian model, we introduce several modifications to improve the reliability of the fit in the presence of sparse scintillation patterns and irregular ACF features.

Figure 2: Simulated two-dimensional scintillation fields for two different values of the ratio between the observing bandwidth $B$ and the injected scintillation decorrelation bandwidth $\nu_{s}$. Left: $B/\nu_{s}=20$, resulting in more isolated scintles across the band. Right: $B/\nu_{s}=180$, producing a much denser scintillation pattern with a larger number of independent scintles.

### 2.2 FRB scintillation analysis pipeline

We developed a pipeline to estimate the scintillation bandwidth by modelling the spectral ACF of the burst spectrum with a classical Lorentzian profile. The aim of the procedure is to obtain a stable estimate of $\nu_{s}$, while minimizing the impact of noise, residual bandpass structure, and large-lag fluctuations that can dominate the fit, when the spectrum contains isolated scintles. Before computing the ACF, frequency channels contaminated by radio frequency interference (RFI) are excluded from the analysis. We then perform a bandpass correction using the off-burst data. For each unmasked frequency channel, we calculate the mean and standard deviation of the off-burst intensity over time. The on-burst dynamic spectrum is normalised by subtracting the corresponding off-burst mean and dividing by its standard deviation. Finally, the normalised on-burst data are averaged over time to obtain the one-dimensional spectrum, $I(\nu)$, used for the ACF analysis. Following the approach of Pradeep E. T. et al. (2025), we define the fractional fluctuations of $I(\nu)$ as

$$x(\nu_{j})=\frac{I(\nu_{j})-\langle I\rangle}{\langle I\rangle},$$

where $\langle I\rangle$ is the mean intensity over the unmasked frequency channels. This normalization removes the overall intensity scale and isolates the relative spectral modulations associated with scintillation. We then compute the spectral ACF from the fractional spectral fluctuations as a function of frequency lag $\Delta\nu$, using all valid pairs of frequency channels $N_{\rm pair}(\Delta\nu)$, while preserving the original channel spacing after RFI excision, as

$${\rm ACF}(\Delta\nu)=\frac{1}{N_{\rm pair}(\Delta\nu)}\sum_{j}x(\nu_{j})\,x(\nu_{j}+\Delta\nu).$$

As a check for residual instrumental structure, in Fig 1 we compare the ACFs computed from the on- and off-burst regions of one representative FRB 20240114A burst from our Effelsberg-100 m Ultra-Broad-Band (UBB) receiver observations, after applying the bandpass normalization. The characteristic structures observed in the on-burst ACF are not present in the off-burst ACF, indicating that they are unlikely to originate from instrumental effects associated with the polyphase filterbank of the receiver backend. We therefore exclude this instrumental origin as the primary cause of the observed ACF structure and proceed with the scintillation analysis.

Measurement noise contributes primarily as a sharp spike at zero lag in the ACF. To avoid biasing the fit, we account for this effect by excluding a small range around $\Delta\nu=0$ from the model optimization, specifically the zero lag and the first adjacent lag on either side. The remaining lags are then fitted with the Lorentzian model defined as:

$$L(\Delta\nu)=\frac{A}{1+(\Delta\nu/\nu_{s})^{2}}+C,$$

where $A$ is the amplitude, $\nu_{s}$ is the scintillation bandwidth, and $C$ is a constant offset included to account for possible residual deviations of the ACF baseline from zero. In this analysis, we assume a single scattering screen, fitting one Lorentzian component to measure a single scintillation frequency scale. To reduce the impact of noise at large frequency lags, we apply a triangular weighting function during the fit. The weighting scale is determined from an initial estimate of the scintillation bandwidth obtained directly from the measured ACF using a half-maximum estimator. This allows the fit to focus on the central region. The weight assigned to each frequency lag is defined as

$$w(\Delta\nu)=\max\left(0,\,1-\frac{|\Delta\nu|}{W}\right),$$

where the characteristic weighting scale is $W=8\nu_{s,0}$, and $\nu_{s,0}$ is the initial estimate of the scintillation bandwidth. The weighting therefore decreases linearly with increasing $|\Delta\nu|$, giving greater weight to the central part of the ACF and progressively downweighting points at larger frequency lags. The Lorentzian parameters are obtained using a bounded least-squares fit with a robust Cauchy loss function.

As an additional consistency check, we also analyze the modulation power spectrum of the mean-subtracted burst spectrum, obtained as the Fourier transform of the frequency ACF. Under the assumption of a Lorentzian ACF, the corresponding power spectrum is expected to follow a two-sided exponential form (Reardon et al. 2019), providing an independent estimate of $\nu_{s}$ (see Appendix A for a derivation):

$$P(f)=A_{\rm ps}\exp\!\left(-2\pi\nu_{\rm s}\,|f|\right)+C_{\rm ps},$$

here $f$ is the Fourier-conjugate variable to frequency and therefore it represents the time lag, $A_{\rm ps}$ is a normalization constant and $C_{\rm ps}$ accounts for a possible residual offset in the power spectrum.

Although the power-spectrum estimate is not used in the analysis presented here, this step is included in the pipeline for completeness and provides an additional consistency check on the agreement of the independently recovered values of $\nu_{s}$ with those obtained from the ACF.

Another parameter that we calculate is the modulation index, conventionally defined as $m=\sigma_{I}/\langle I\rangle$, where $\langle I\rangle$ is the mean intensity and $\sigma_{I}$ is the standard deviation of the intensity across the considered frequency range. In our analysis, following Pradeep E. T. et al. (2025), We estimate the modulation index from the zero-lag value of the Lorentzian fitted to the ACF as

$$m=\sqrt{A+C}.$$

Finally, we estimate the uncertainty on $\nu_{s}$, following the finite scintile error (FSE) approach of (Cordes 1986; Brown et al. 2025) as

$$\sigma_{\nu_{\rm s}}=\frac{\nu_{\rm s}}{2\ln 2\,\sqrt{N_{\rm d}}},$$

where the effective number of independent scintles across the observing band is

$$N_{\rm d}=1+\eta\frac{B}{\nu_{\rm s}}$$

(Cordes and Rickett 1998). Here, $B$ is the usable receiver bandwidth and $\eta$ is a filling factor. A scintle filling factor of $\eta\sim 0.1$–$0.3$ is typically assumed in the literature (Cordes and Shannon 2010).

We note that the uncertainties discussed throughout this work are systematic, while the contribution from thermal noise is not included.

Figure 3: Top: Examples of individual simulated ACF realizations (grey) for different scintle numbers, compared with the theoretical Lorentzian expectation (black). The yellow dashed line represents the fit obtained with our analysis pipeline. As the number of scintles decreases (right to left), the ACF becomes increasingly noisy and exhibits larger deviations from the ideal profile. Bottom: Comparison between the theoretical Lorentzian ACF (black) and the mean ACF (red) obtained by averaging 50 independent simulated ACFs, shown in the background. The dashed orange curve represents the Lorentzian fit recovered by our developed pipeline. In all simulations, the input scintillation bandwidth is $\nu_{s,\mathrm{input}}=1\penalty\ \mathrm{kHz}$, while the boxes report the fitted $\nu_{s}$ for both the individual realizations (top panels) and the mean ACFs (bottom panels).

## 3 Observational data

FRB 20240114A is a recently discovered repeating fast radio burst source first reported by the CHIME/FRB Collaboration in early 2024 (Shin and CHIME/FRB Collaboration 2024). Shortly after its detection, the source entered an exceptionally active bursting phase, rapidly becoming one of the most hyperactive repeaters observed to date and triggering extensive follow-up campaigns across multiple radio observatories, including FAST, MeerKAT, GMRT, Parkes, and Effelsberg (e.g. Panda et al. (2025); Uttarkar et al. (2026); Limaye et al. (2026)).

In this work, we analyse data observed with the Effelsberg UBB receiver system , covering approximately 1.3–6.0 GHz in five subbands and recorded with the Effelsberg Direct Digitisation (EDD) backend (Barr et al. 2026). Data detection is explained in detail in Eppel et al. (2025) and Limaye et al. (2026). We focus on the most active observing epoch, corresponding to 23 May 2024 (MJD 60453), which contains several hundred bursts. These exhibit complex spectro-temporal morphologies, and strong frequency-dependent activity (Limaye et al. 2026), with a significant fraction showing band-limited structure.

To build our own high-quality sample for scintillation analysis, we performed a single-pulse search on the search-mode data using the BLInd Single Pulse Search (BLISS) pipeline (Bause et al. 2026), based on TransientX (Men and Barr 2024) and PRESTO (Ransom 2001). We then selected the highest signal-to-noise and most broadband bursts for further analysis. The data have a frequency resolution of 500 kHz, just sufficient to resolve the scintillation bandwidth predicted for this line of sight from UBB Band 1 onwards. For FRB 20240114A, the NE2025 Galactic electron-density model (Ocker and Cordes 2026) predicts a scintillation bandwidth of approximately 0.52 MHz at a central frequency of 1 GHz. Previous observations, however, have reported different scintillation behaviour across frequency. Using MeerKAT UHF observations, Tian et al. (2024) measured a scintillation bandwidth of $\nu_{s}=4.36\pm 0.11$ MHz at 847 MHz, substantially larger than the Galactic prediction. In contrast, Shin et al. (2026) found no convincing evidence for astrophysical scintillation in the CHIME range of 400–800 MHz band, although they noted that the non-detection could be influenced by systematics, self-noise, or decoherence. Together, these results motivate the importance of measurements over a broad frequency coverage, like the one by the Effelsberg UBB observations. We apply our scintillation analysis pipeline to the selected bursts across the five UBB subbands to independently measure the scintillation properties with our fitting procedure. While the ACFs of individual bursts often exhibit substantial variability due to band-limited and irregular spectral structure, by averaging multiple ACFs we obtain a more reliable estimate of the scintillation bandwidth. This is a key advantage of repeating FRBs for scintillation studies.

## 4 Simulated data

Before investigating the impact of scintillation on individual FRB spectra in the next subsection, we first illustrate the underlying scintillation field from which these spectra are obtained. Fig 2 shows simulated two-dimensional scintillation fields with different scintle densities. In particular, as the observing bandwidth ($B$) increases and becomes much larger than the injected scintillation decorrelation bandwidth $(\nu_{s})$, the scintillation pattern evolves from a sparse field containing isolated bright scintles (left) to a more densely populated field (right). Since an observed FRB samples the scintillation field at a single instant in time, each burst spectrum corresponds to a one-dimensional slice through one of these fields. This visualisation provides an intuitive picture of how the underlying pattern gives rise to the spectral structures observed in individual FRBs. We do not describe the generation of these two-dimensional scintillation fields here; instead, the following subsection details the simulations used to generate the individual FRB spectra and their corresponding ACFs, which form the basis of the analysis presented in this work. Both the two-dimensional time-frequency and one-dimensional frequency-only simulation implementations are publicly available. .

### 4.1 Simulation design

To investigate how limited scintillation patterns affect the morphology of the frequency ACF, we developed a simulation framework that generates synthetic scintillation spectra with a controlled scintillation bandwidth. We consider the simplified case of a single effective two-dimensional scattering screen wherein the resulting ACF is classically expected to follow the single Lorentzian profile with scintillation bandwidth $\nu_{s}$. Our simulations assume a constant scintillation bandwidth across the observing band. While this approximation is expected to be valid for a relatively narrow bandwidth, frequency-dependent scintillation may affect the ACF morphology. We plan to investigate this effect in future work.

Details on the simulation method are described in Appendix A. The simulation generates a complex electric field spectrum $E(\nu)$ over a total bandwidth $B$, sampled with $N_{\nu}$ frequency channels. The observed intensity spectrum is then obtained from $I(\nu)=|E(\nu)|^{2}$ and normalised by its mean intensity in order to isolate the scintillation fluctuations. The characteristic scintillation bandwidth is introduced as an input parameter, hereafter denoted as $\nu_{s,\rm input}$, and sets the typical frequency scale of the spectral structures. Another input parameter is the number of images, $N_{\rm im}$, which represents the number of scattered wave components that are summed to produce a single realisation of the scintillation intensity. In the simulations presented here, the scintillation bandwidth is sampled by 10 frequency channels. The full synthetic spectrum contains 1000 scintles, corresponding to a total of 10000 frequency channels, and is generated from the interference of 10000 scattered image components. To study finite-scintle effects, we progressively truncate the simulated spectrum into subsets with different bandwidths, corresponding to different numbers of scintles across the band, given by $N_{\rm scint}\sim B/\nu_{s,\rm input}$. We denote the intensity spectrum within each of these subsets as $I_{\rm sub}$ and use the corresponding values of $N_{\rm scint}$ to indicate our simulated cases. As the frequency range is progressively truncated, both the available bandwidth and the number of frequency channels decrease, while the frequency resolution remains fixed. For each $I_{\rm sub}$, we calculate the fractional intensity fluctuations following Equation 1, using the mean intensity within the corresponding frequency range. The simulation then computes the frequency ACF and compares it with the theoretical Lorentzian prediction. Fig 3 illustrates that, as the number of scintles decreases (right to left), the recovered ACF exhibits increasingly irregular structure across frequency lags, resulting in progressively larger deviations from the ideal Lorentzian profile.

To quantify these effects, we generate 1500 independent spectra for each $N_{\rm scint}$; these are processed through the scintillation analysis pipeline described in Section 2.2, following the methodology that we present in Section 4.2. This simulation therefore provides a controlled framework for evaluating under which conditions the recovered ACF converges to the theoretical expectation and for assessing how irregular scintillation features affect the stability and interpretation of Lorentzian ACF fitting in FRB observations.

### 4.2 Assessment of the uncertainty

We now investigate the uncertainty associated with the recovery of $\nu_{s}$. For each $N_{\rm scint}$ case, we randomly select 50 realizations from the simulated ensemble and calculate the standard deviation of the recovered $\nu_{s}$ values, which we use as an empirical estimate of the uncertainty on an individual ACF measurement. We choose 50 as a representative sample size for the number of bursts that may be available in real observations. To assess the stability of this estimate, we repeat the procedure 1000 times for each $N_{\rm scint}$ case, creating a new random sample of 50 realizations each time and calculating the corresponding $\sigma_{\nu_{s}}$. We then compare these empirical uncertainties with the FSE predicted by Equation 7, using the known spectral bandwidth and input scintillation bandwidth of the simulations. This provides a controlled test of whether the FSE correctly describes the uncertainty of an individual band-limited spectrum and how sensitive this comparison is to the particular set of realizations considered. We use the standard deviation of the recovered $\nu_{s}$ values across 50 realizations rather than the formal uncertainty returned by the ACF fit, as the latter can substantially underestimate true measurement uncertainties. The resulting empirical scatter therefore provides a more realistic basis for comparison with the FSE prediction.

A similar procedure is used to recover an empirical value of the filling factor, $\eta$. For each $N_{\rm scint}$ case and each of the 1000 random selections, the measured $\sigma_{\nu_{s}}$ is used to infer $\eta$ by inverting the finite-scintle relations in Equations 7 and 8. This results in a distribution of 1000 inferred $\eta$ values for each $N_{\rm scint}$ case, which we characterize using its median and the 15th–90th percentile interval.

### 4.3 ACF averaging for repeating FRBs

We further investigate the effect of averaging multiple independent ACFs on the recovery of the scintillation bandwidth, and how this depends on the number of ACFs included in the average. For each $N_{\rm scint}$ case, the 1500 simulated spectra are divided into groups of different sizes, $N_{\rm group}$, and their corresponding ACFs are averaged before applying the Lorentzian fitting procedure. By varying $N_{\rm group}$, we assess whether increasing the number of averaged ACFs leads to a more stable recovery of $\nu_{s}$. This is particularly relevant for repeating FRBs, where multiple independent burst spectra may be available and can be combined to obtain a more robust estimate of the characteristic scintillation bandwidth.

## 5 Results and discussion

In this section, we present the results of modelling the scintillation properties in both the simulated and observational data. We first identify how the finite number of scintles affects the recovery of the scintillation bandwidth, $\nu_{s}$, and its associated uncertainty. We then use these results to evaluate the finite scintle error prescription and constrain the filling factor $\eta$, to see under which conditions we could subsequently apply it to the individual burst measurements of FRB 20240114A. Finally, we examine how averaging different numbers of independent ACFs affects the stability of the recovered $\nu_{s}$.

### 5.1 Individual ACF measurements and finite-scintle uncertainties

#### 5.1.1 Simulation

To study the effect of finite bandwidth on individual ACF modelling, we analyse each simulated spectrum independently. For each subband, corresponding to a different $N_{\rm scint}$, we compute the ACF of the subbanded intensity spectrum, as described in Section 4.1, and apply the fitting procedure of our pipeline, described in Section 2.2 to recover the scintillation bandwidth.

In the top panels of Fig 3, we show the results for three different $N_{\rm scint}$; as the bandwidth is reduced and fewer scintles are included, the ACF becomes less smooth and increasingly deviates from the ideal Lorentzian shape. In particular, for the case of 950 scintles (top right), corresponding to nearly the full simulated bandwidth, the ACF from an individual realization is generally in good agreement with the theoretical Lorentzian model. Similar behaviour is observed for most of the displayed 50 realizations in the lower right panel plot of the same Figure. However, this represents an ideal scenario and differs from what we observe in our data.

At lower numbers of scintles, such as the 60- and 15-scintle cases (see also top left and top central panels of Fig 3), the ACFs become increasingly irregular and more closely resemble the observational data, with the characteristic wiggles becoming particularly prominent for 15 scintles. This makes it more likely that the fitting procedure will recover a scintillation bandwidth that deviates from the true value, representing an important limitation when dealing with the finite bandwidth available for real FRBs. The triangular weighting (Equation 4) used in the fitting procedure helps to reduce the importance of the outer lags and gives more weight to the central part of the ACF, where the decorrelation scale is measured. However, the fitting remains unreliable for particularly noisy ACFs.

We also explored an alternative normalization in which the fractional intensity fluctuations are defined as $(I_{\rm sub}-\langle I_{\rm full}\rangle)/\langle I_{\rm full}\rangle$, where the mean is computed from the full simulated spectrum rather than from the subbanded spectrum. With this normalization, the individual ACFs obtained for different $N_{\rm scint}$ become considerably more similar to one another, reducing the diversity of features seen across the different subband sizes in Fig 3. This demonstrates that the offset originates from the use of the subband mean in the normalization procedure. Nevertheless, we adopt the subband-based normalization throughout, as it better reflects real observations, where the mean of the full underlying spectrum is not available.

In summary, our simulations demonstrate that finite bandwidth limits the reliability of individual ACF fittings, with fewer scintles increasing deviations from the true scintillation model.

#### 5.1.2 Testing the finite scintle error prescription

We now use the distributions of recovered $\nu_{s}$ obtained from the individual simulated spectra to test whether the finite scintle error (FSE) prescription introduced in Section 2.2 provides a reliable estimate of their uncertainty. For each $N_{\rm scint}$ case, we compare the measured scatter in $\nu_{s}$, estimated following the procedure described in Section 4.2, with the median of the fitting uncertainties and the FSE calculated using the known spectral bandwidth, $B$, and the input scintillation bandwidth, $\nu_{s,\rm input}$. To assess the dependence of the FSE estimate on the assumed filling factor, we consider three values, $\eta=0.1$, $0.2$, and $0.3$, spanning the commonly adopted range (Cordes and Shannon 2010). Fig 4 shows how the agreement between the FSE and the measured scatter depends on the adopted value of $\eta$, with the discrepancy being most pronounced at low $N_{\rm scint}$ and decreasing as $N_{\rm scint}$ increases. At the same time, the FSE estimates are generally larger than the median formal uncertainties from the individual ACF fits, indicating that the fitting uncertainties alone are even more likely to underestimate the true measurement uncertainty. Given this difference, we use the measured scatter to empirically constrain the filling factor $\eta$. The resulting distributions are summarized in Fig 5 by their median and 15th–90th percentile intervals.

Figure 4: Comparison between the empirical uncertainty on the scintillation bandwidth and the FSE. For each simulated scintle case, the orange bars show the standard deviation of the recovered scintillation bandwidths across 50 randomly selected realizations. The FSE predictions (Equation 7) are evaluated using $\nu_{\rm s,input}$ for three different values of the filling factor, $\eta=0.1$, $0.2$, and $0.3$, and are shown using different shades of blue. The black diamonds represent the median of the formal uncertainties from the individual ACF fits, highlighting that the fitting uncertainties are substantially smaller than the empirical scatter and therefore underestimate the true measurement uncertainty, particularly at low $N_{\rm scint}$. The same comparison is repeated for 1000 random selections of 50 realizations, with qualitatively similar behaviour.

The recovered $\eta$ becomes increasingly stable with increasing $N_{\rm scint}$ and converges towards $\eta\simeq 0.05$–$0.06$ for the better-constrained cases, below the commonly adopted value of $\eta=0.2$. For $N_{\rm scint}\leq 25$, the measured scatter can exceed the limit $\sigma_{\nu_{s}}>\nu_{s,\rm input}/(2\ln 2)$, resulting in negative inferred values of the filling factor. Since $\eta<0$ has no physical interpretation, this indicates that the FSE prescription cannot reproduce the simulated scatter in this regime. Overall, the simulations indicate that the FSE becomes more representative as the number of scintles increases. This is because the standard FSE equation assumes Gaussian statistics, while at low $N_{\rm scint}$ the statistics are no longer Gaussian and the equation begins to fail.

Based on the convergence obtained for the better-constrained cases, we conclude that $\eta=0.055$ could provide a reasonable empirical filling factor for the FSE estimates.

#### 5.1.3 Uncertainty estimation at low $N_{\rm scint}$

We explore a possible approach to estimate the uncertainty on $\nu_{s}$ at low $N_{\rm scint}$. For each simulated realization, we define the ratio between the recovered and input scintillation bandwidth as $r=\nu_{s}^{\prime}/\nu_{s,\rm input}$, where $r=1$ corresponds to a perfect recovery of $\nu_{s,\rm input}$. At low $N_{\rm scint}$, we expect that the recovered values show a broad distribution around $r=1$, therefore a larger uncertainty on $\nu_{s}$, which becomes progressively narrower as $N_{\rm scint}$ increases. We describe these distributions using a Gamma distribution:

$$f(r;\alpha,\theta)=\frac{1}{\Gamma(\alpha)\theta^{\alpha}}r^{\alpha-1}\exp\left(-\frac{r}{\theta}\right),$$

where $\alpha$ and $\theta$ are the shape and scale parameters, respectively. We set $\theta=1/\alpha$, which fixes the mean of the distribution to $\langle r\rangle=1$, and assume that the shape parameter increases linearly with the number of scintles, such that $\alpha=xN_{\rm scint}$. Here $x$ is a proportionality factor determined from the simulations. All simulated distributions are fitted simultaneously, with $x$ as a global free parameter. The normalised distributions and corresponding Gamma fits are shown in Fig 6, where we also report the best-fitting value of $x$. For the simulation setup considered here, the simultaneous fit gives the global parameter $x=0.126$. We use the Gamma model calibrated on the simulations as a possible prescription to estimate the uncertainties of the individual bursts in the observational data, after first evaluating the performance of the standard FSE in the corresponding $N_{\rm scint}$ regime. The calibrated Gamma distribution could then be used to construct, for each measured $\nu_{s}^{\prime}$, a posterior distribution for the underlying true scintillation bandwidth $\nu_{s}$. The median of this distribution would provide an estimate of $\nu_{s}$, while the 16th and 84th percentiles would define its 68% reliable interval.

Figure 5: Recovery of the effective filling factor, $\eta$, for the different simulated scintle cases. For each $N_{\rm scint}$, $\eta$ is inferred from the measured scatter of the scintillation bandwidths recovered from the simulated spectra and using the known $\nu_{\rm s,input}$ in the FSE. The analysis is repeated for 1000 random selections of 50 realizations from the full simulated ensemble. White diamonds show the median recovered $\eta$, while the horizontal error bars indicate the 15th–90th percentile range of the resulting distributions. For the $N_{\rm scint}\leq 25$ cases, the inversion yields $\eta<0$, which has no physical interpretation. The vertical dashed line marks the reference value $\eta=0.2$.

#### 5.1.4 Expected number of scintles in FRB observations

To assess whether the number of scintles explored in our simulations is representative of real FRB observations, we consider three lines of sight away from the Galactic plane and use NE2025 to estimate the Milky Way contribution to the scintillation bandwidth up to a distance of $1\penalty\ \mathrm{kpc}$ along each line of sight. We selected these off-plane directions by looking at the sky distribution of CHIME FRBs in Patil et al. (2026). We obtain $\nu_{s}\sim 5$–$10$ MHz at 1 GHz and scale these values, assuming the Kolmogorov relation $\nu_{s}\propto\nu^{4.4}$, to the observing bands of three representative FRB instruments: LOFAR (110–188 MHz) (Chawla et al. 2025), CHIME (400–800 MHz) (Patil et al. 2026), and DSA (880–980, 1310–1510, and 1650–1950 MHz) (Connor et al. 2026). At LOFAR and CHIME frequencies, $\nu_{s}$ is much smaller than the observing bandwidth, corresponding to $N_{\rm scint}$ of order $\sim 10^{4}$ and $\sim 10^{2}$–$10^{3}$, respectively. At DSA frequencies, however, the rapid increase of $\nu_{s}$ progressively reduces $N_{\rm scint}$. In this regime, $\nu_{s}$ becomes comparable to the available bandwidth and the ACF is determined by a limited number of scintles. This highlights the importance of the ratio $B/\nu_{s}$ when interpreting the ACF and estimating the uncertainty on $\nu_{s}$. For FRBs closer to the Galactic plane stronger scattering is expected to produce narrower scintillation bandwidths hence a larger number of scintles is expected.

Figure 6: Distributions of the recovered-to-input scintillation bandwidth ratio, $\nu_{s}^{\prime}/\nu_{s,\rm input}$, for different simulated values of $N_{\rm scint}$. Each histogram shows the distribution obtained from the individual simulated realizations, while the solid curves show the corresponding Gamma model from the simultaneous fit to all $N_{\rm scint}$ cases. The shape parameter is given by $\alpha=xN_{\rm scint}$, with the best-fitting global parameter $x=0.126$. The vertical dashed line marks $\nu_{s}^{\prime}/\nu_{s,\rm input}=1$, corresponding to perfect recovery of the input scintillation bandwidth. The distributions become progressively broader and more asymmetric toward low $N_{\rm scint}$, illustrating the increasing scatter in the recovered $\nu_{s}$.

#### 5.1.5 Individual bursts of FRB 20240114A

We now present the results from modelling the ACFs of individual bursts of FRB 20240114A observed with the Effelsberg UBB receiver in a specific epoch of hyper-activity. Here, we focus only on the analysis performed on the bursts observed in Band 2, covering approximately 1940–2589 MHz. In particular, we select the 33 bursts with the highest S/N in this band in order to reduce the influence of noise on the ACF measurements.

For each burst, we manually select the frequency range containing the emission and remove channels affected by RFI. This provides a burst-specific usable bandwidth, determined by the spectral extent of the emission and the excluded channels. We then compute the frequency ACF using Equation 2 and apply the fitting procedure described in Section 2.2 to measure the scintillation bandwidth.

In Fig 7, we present example dynamic spectra and their corresponding ACFs for FRB 20240114A. They illustrate the diversity of band-limited spectral morphologies and the corresponding variations in the shape and quality of the measured ACFs. Bursts with narrower usable bandwidths and noisier spectra generally produce less smooth ACFs, with prominent fluctuations that can make the Lorentzian fit less reliable. In contrast, bursts spanning a larger usable bandwidth tend to produce smoother ACFs, consistent with the finite-bandwidth effects found in our simulations. However, this behaviour is less straightforward in real data, where additional effects such as noise, RFI, and intrinsic spectral structure can complicate the ACF and its interpretation even for bursts with broad frequency coverage.

In Fig 7, we report only the formal uncertainty associated with the fitting procedure for each individual measurement of $\nu_{s}$. We do not apply the FSE at this stage. In the following section, we investigate whether combining the available measurements provides a more stable estimate of the characteristic $\nu_{s}$, which can then be used to assess the applicability of the FSE prescription to the observations.

Figure 7: Example bursts from FRB 20240114A observed in UBB Band 2 and their corresponding frequency ACFs. The black curves show the best-fitting Lorentzian models. The scintillation bandwidth, $\nu_{s}$, obtained from each individual ACF and its associated formal fit uncertainty are reported in each panel.

### 5.2 ACF averaging across multiple bursts

We now consider the case where multiple bursts are available and investigate how combining their individual ACFs can improve the measurement of the scintillation bandwidth.

#### 5.2.1 Simulations

The bottom panels of Fig. 3 illustrate the effect of averaging 50 independent ACFs for two very different regimes, with $N_{\rm scint}=15$, representative of our observations, and $N_{\rm scint}=950$, representing the ideal case of dense scintillation structures across the observing bandwidth. As discussed above, 50 realizations were chosen to represent a realistic number of bursts that may be available in observations. Averaging reduces the fluctuations of the individual ACFs and produces a smoother profile that can be more reliably modelled. The improvement is particularly evident for $N_{\rm scint}=15$, where individual ACFs show substantial fluctuations and the characteristic wiggles. Despite this challenging regime, the averaged ACF approaches a Lorentzian profile and is well modelled by the fitting procedure. Instead, for $N_{\rm scint}=950$, the individual ACFs are already considerably smoother, and their average closely follows the expected profile.

We note that bursts occurring within the same scintillation timescale are expected to show correlated ACF structures. However, our simulations focus on independent realizations to investigate how averaging uncorrelated ACFs reduces fluctuations. These results demonstrate that averaging multiple independent ACFs can mitigate finite-scintle variability and improve the recovery of $\nu_{s}$, supporting its application to repeating FRBs for which multiple burst spectra are available.

#### 5.2.2 Analysis of FRB 20240114A

Motivated by the improved stability obtained by averaging the simulated ACFs, we now apply the same approach to the observational data of FRB 20240114A. Our dataset consists of six hours of observations, spanning a few predicted scintillation timescales. While the scintillation of some close-by bursts can be correlated, the whole sample of ACFs contains sufficiently independent data such that their average has reduced fluctuations and provides a more stable estimate of the scintillation bandwidth. This time, to account for the fact that the observed bursts have different bandwidths, we obtain a weighted average of their ACFs, defined as:

$$\overline{C}(\Delta\nu)=\frac{\sum_{i}W_{i}(\Delta\nu)\,C_{i}(\Delta\nu)}{\sum_{i}W_{i}(\Delta\nu)},$$

$$W_{i}(\Delta\nu)=N_{{\rm pair},i}(\Delta\nu)\,$$

with $N_{{\rm pair},i}(\Delta\nu)$ the number of valid channel pairs contributing to the ACF of burst $i$ at frequency lag $\Delta\nu$. This technique gives greater weight to ACF measurements supported by a larger usable spectral range, where the single modelling is supposed to be more reliable. We note that, since the weights depend on $\Delta\nu$, the relative contribution of individual bursts varies across the ACF, which may introduce small changes in the shape of the averaged ACF.

The weighted average ACF is presented in the bottom panel of Fig 8. We then apply the fitting procedure described in Section 2.2 to the weighted average ACF and determine the scintillation bandwidth from the best-fitting Lorentzian model, denoting the value obtained from the weighted-average ACF as $\overline{\nu}_{s}$. Despite the fluctuations introduced by the individual ACFs, their combination produces a more stable central ACF structure and therefore a more robust estimate of the characteristic scintillation bandwidth. Importantly, averaging bursts obtained within a single observing session is not expected to bias the inferred scintillation bandwidth, since significant changes in the scintillation pattern are expected on the longer refractive timescale, when the effective line of sight samples a different region of the scattering screen.

Modelling the weighted average ACF in UBB Band 2 with the single-Lorentzian model of Equation 3 yields a scintillation bandwidth of $\overline{\nu}_{s}\simeq 17.50$ MHz, as reported in the bottom panel of Fig 8. The NE2025 prediction of $\nu_{s}\simeq 0.52$ MHz at 1 GHz corresponds to $\simeq 18.96$ MHz at the central frequency of Band 2 ($2.2645$ GHz), assuming the standard Kolmogorov scaling $\nu_{s}\propto\nu^{4.4}$. Our measurement is therefore in good agreement with the NE2025 prediction in this band.

However, we note that this weighted-average ACF shows a narrow central peak that is not fully captured by the single-Lorentzian model. We therefore also explored a double-Lorentzian description of the form

$${\rm ACF}(\Delta\nu)=\frac{A_{1}}{1+(\Delta\nu/\nu_{s,1})^{2}}+\frac{A_{2}}{1+(\Delta\nu/\nu_{s,2})^{2}}+C,$$

here $\nu_{s,1}$ and $\nu_{s,2}$ represent two characteristic scintillation scales. A more complete two-screen treatment can also include a mixed term arising from the combined modulation of the two screens (Pradeep E. T. et al. 2025), which is not included in our two-Lorentzian model.

Hence, the presence of two distinct scales may indicate scintillation arising from more than one scattering screen. In such a scenario, one scale is usually associated with scintillation in the Milky Way, while the other could originate from a screen closer to the FRB or within its host environment. Here, we demonstrate that a two-screen scenario is favoured by the ACF analysis. We measure scintillation scales of $\overline{\nu}_{s,1}=2.11$ MHz and $\overline{\nu}_{s,2}=20.60$ MHz. The broader scale remains consistent with the NE2025 prediction, while the origin of the narrower scale requires further investigation.

A comparison of the single- and double-Lorentzian models is shown in the bottom panel of Fig. 8. Detailed modelling is left for future work; here, we primarily focus on demonstrating that, despite the variability observed among individual bursts, the weighted-average ACF remains stable. Determining the most appropriate model will ultimately depend on the scintillation scenario that best describes the observed ACF behaviour.

### 5.3 Uncertainty of the observational measurements

#### 5.3.1 Individual burst uncertainties

In the previous subsection, we discussed that the weighted average ACF provides a more stable estimate of the characteristic scintillation bandwidth. We therefore use its value together with the usable bandwidth of each burst, $B_{i}$, to estimate their corresponding number of scintles as $N_{{\rm scint,mean},i}=\frac{B_{i}}{\overline{\nu}_{s}}$. We find that most bursts fall in the low-$N_{\rm scint}$ regime, where our simulations show that the FSE does not reliably describe the uncertainty on $\nu_{s}$.

Consequently, rather than applying the FSE in this regime, we use the Gamma distribution calibrated on the simulations, as reported in Subsection 5.1.3. Before applying the Gamma model, we test whether the scatter predicted by the simulation is consistent with that observed in the data. We restrict this comparison to the 22 bursts with reliable individual ACF fits, excluding the cases around $\nu_{s}^{\prime}\sim 50$ MHz for which the fitting procedure does not reliably constrain the noisier ACFs. From the variance of the Gamma distribution, the expected uncertainty for each burst is

$$\sigma_{\Gamma,i}=\frac{\overline{\nu}_{s}}{\sqrt{xN_{{\rm scint},i}}}$$

where $N_{{\rm scint},i}=B_{i}/\overline{\nu}_{s}$, $\overline{\nu}_{s}=17.49$ MHz is obtained from the weighted-average ACF and $x=0.126$ is derived from the simulations. We then calculate:

$$\chi^{2}=\sum_{i}\left(\frac{\nu_{s,i}^{\prime}-\overline{\nu}_{s}}{\sigma_{\Gamma,i}}\right)^{2}.$$

For the $N=22$ bursts retained in this comparison, we obtain $\chi^{2}\simeq 12.01$, or $\chi^{2}/N\simeq 0.55$. We therefore consider the Gamma-derived uncertainties to provide an acceptable description of the observed scatter, although the value below unity indicates that the predicted scatter is larger than that observed in the data. For a given burst, the measured scintillation bandwidth $\nu_{s}^{\prime}$ and the usable bandwidth $B$ are fixed. We then consider a range of possible values for the true $\nu_{s}$ and calculate the corresponding $N_{\rm scint}$ and the Gamma shape parameter $\alpha=xN_{\rm scint}$, considering $x=0.126$ as obtained from the simulations (see also Subsection 5.1.3 and Fig 6). The likelihood of measuring $\nu_{s}^{\prime}$ for a given true $\nu_{s}$ is then

$$p(\nu_{s}^{\prime}\mid\nu_{s},B)=\frac{1}{\nu_{s}}\frac{\alpha^{\alpha}}{\Gamma(\alpha)}\left(\frac{\nu_{s}^{\prime}}{\nu_{s}}\right)^{\alpha-1}\exp\left(-\alpha\frac{\nu_{s}^{\prime}}{\nu_{s}}\right).$$

Assuming a flat prior, such that all allowed values of $\nu_{s}$ are initially considered equally likely, we normalise this likelihood to obtain the posterior:

$$p(\nu_{s}\mid\nu_{s}^{\prime},B)=\frac{p(\nu_{s}^{\prime}\mid\nu_{s},B)}{\int p(\nu_{s}^{\prime}\mid\nu_{s},B)\,d\nu_{s}}.$$

We take the posterior median as the inferred $\nu_{s}$, with the 16th and 84th percentiles defining its 68% reliable interval. The resulting estimates are shown in Fig 9, together with the measured $\nu_{s}^{\prime}$ values. The posterior median values are often shifted towards larger $\nu_{s}$, reflecting the asymmetric posterior distributions resulting from the Gamma-based inference. For a very few bursts, the measured $\nu_{s}^{\prime}$ lies above the posterior median. This may be influenced by the adopted condition $N_{\rm scint}\geq 5$, which, through $N_{\rm scint}=B/\nu_{s}$, imposes the burst-dependent upper limit $\nu_{s}\leq B/5$ and restricts the high-$\nu_{s}$ side of the posterior. Overall, the posterior uncertainties are broad and asymmetric, reflecting the scatter found in the simulations.

An alternative way to estimate these uncertainties would be to simulate the specific bandwidth, RFI, and noise properties of each burst, which we plan to explore in future work.

#### 5.3.2 Uncertainty on the average ACF

For the weighted average ACF, the uncertainty is estimated separately. Since the contributing bursts cover different frequency ranges, a single representative bandwidth $B$ cannot be unambiguously defined for the combined measurement, preventing a direct application of the FSE prescription. We therefore estimate the uncertainty empirically from the burst sample using bootstrap resampling. In each bootstrap iteration, we resample the same number of bursts as in the original sample, construct the weighted average ACF, and repeat the Lorentzian fit. We perform 3000 iterations and use the 16th and 84th percentiles of the resulting $\overline{\nu}_{s}$ distribution to define the uncertainty on the combined measurement, reflecting the variation in $\overline{\nu}_{s}$ across the different bootstrap realizations. The resulting distribution is shown in the top panel of Fig 8.

Figure 8: Top:Bootstrap distribution of the scintillation bandwidth recovered from the weighted-average ACF using the single-Lorentzian model. The dashed lines indicate the 16th and 84th percentiles of the recovered $\overline{\nu}_{s}$ distribution. Bottom: Weighted-average ACF obtained from 33 bursts in UBB Band 2, shown in black, with the ACFs of the individual bursts displayed in the background. The best-fitting single- and double-Lorentzian models are overlaid for comparison. The single-Lorentzian fit provides a single characteristic scintillation bandwidth, $\overline{\nu}_{s}$, whereas the double-Lorentzian model yields two characteristic scintillation scales, $\overline{\nu}_{s,1}$ and $\overline{\nu}_{s,2}$.

### 5.4 Effect of the number of averaged ACFs

Additionally, we use the simulations to test how the number of spectra included in the average affects the recovered scintillation bandwidth. For each $N_{\rm scint}$ case, we average different numbers of ACFs, $N_{\rm group}$, and fit the resulting mean ACF with the same Lorentzian model used for the individual spectra. We then compare the recovered $\overline{\nu}_{s}$ with the known input value, $\nu_{s,\rm input}$.

Fig 10 shows the $\nu_{s}$ values recovered from the individual spectra and from the averaged ACFs for different $N_{\rm group}$. As more spectra are averaged, the recovered $\overline{\nu}_{s}$ becomes more stable and converges towards the input value. This improvement benefits the low $N_{\rm scint}$ cases, where the individual measurements exhibit a larger scatter. This test is relevant for our observations, where the number of bursts available for averaging is limited by the S/N, usable bandwidth, and RFI contamination. In most UBB bands, we used approximately 33 selected bursts. Although this is a relatively small sample, our simulations show that averaging a similar number of spectra can already provide a stable estimate of $\nu_{s}$. A larger sample of bursts, particularly with high S/N and especially broad usable bandwidth, would further improve the measurement.

### 5.5 Modulation index of simulated spectra

Finally, as a further diagnostic, we investigate the behaviour of the recovered modulation index, $m$, as a function of $N_{\rm scint}$ in the simulated spectra. For each value of $N_{\rm scint}$, we use 1500 independent realizations and estimate the modulation index from the fitting procedure according to Equation 6. We then calculate the mean modulation index across the realizations for each $N_{\rm scint}$. Since our simulations describe scintillation produced by a single scattering screen, the modulation index is expected to approach $m\simeq 1$. Fig 11 shows that the number of scintles contained within the available bandwidth can affect the recovered modulation index, particularly at low $N_{\rm scint}$, where both a larger scatter and a deviation of the mean from unity are observed. As $N_{\rm scint}$ increases, the distribution becomes progressively narrower and the mean approaches $m\simeq 1$. We include this result as a consistency check and to highlight the potential effect of a limited number of scintles within the observing bandwidth on modulation-index measurements.

Figure 9: Individual scintillation bandwidth measurements and posterior estimates for the bursts in UBB Band 2. Black crosses show the measured scintillation bandwidths $\nu_{s}^{\prime}$, with marker size scaling with burst S/N. The coloured points show the median of the posterior distribution for the underlying $\nu_{s}$, with the error bars indicating the corresponding 68% reliable intervals (16th–84th percentiles). The colour indicates $N_{\rm scint}$, calculated using the usable bandwidth of each burst and $\overline{\nu}_{s}=17.49$ MHz obtained from the weighted-average ACF. The posterior estimates are generally consistent with the measured values, with broad and asymmetric intervals reflecting the larger uncertainty expected in the low-$N_{\rm scint}$ regime.

Figure 10: Recovered scintillation bandwidth,$\nu_{s}$, as a function of $N_{\rm scint}$. Each violin represents the distribution obtained from the 20000 individual simulated realizations, with its width indicating the relative concentration of recovered values. The star indicates the mean $\nu_{s}$ recovered from the individual realizations. The different symbols indicate the $\overline{\nu}_{s}$ values recovered from mean ACFs constructed using different group sizes, $N_{\rm group}$. The dashed horizontal line indicates the injected $\nu_{\rm s,input}$.

## 6 Conclusions

In this work, we investigated the challenges and uncertainties associated with modelling the scintillation frequency scale in FRBs when the available observing bandwidth is limited. Using controlled simulations with a known input scintillation bandwidth, we tested both individual ACF measurements and the averaging of multiple independent ACFs. We then applied the same analysis to observations of the repeating FRB 20240114A obtained with the Effelsberg UBB receiver. Our main conclusions are:

- The reliability of individual ACFs measurements strongly depends on the number of scintillation features, or scintles, across the bandwidth. As $N_{\rm scint}$ decreases, the ACF develops more prominent wiggles and deviates from the expected Lorentzian profile, leading to a larger scatter in the recovered $\nu_{s}$. Therefore, such ACF structure can arise naturally from isolated scintle cases and does not necessarily imply additional complexity in the scattering medium.

- From the simulations we found that the FSE prescription generally underestimates the scatter recovered from the individual simulated spectra when the commonly adopted filling factor $\eta\sim 0.1$–$0.3$ is used. In the better-constrained, higher-$N_{\rm scint}$ cases, the empirically recovered filling factor converges towards $\eta\simeq 0.05$–$0.06$. At $N_{\rm scint}\leq 25$, the scatter of the simulated ACFs is too large to be reproduced by any physical value of $\eta$, indicating a limitation of the FSE prescription in the low-scintle regime.

- In the low-$N_{\rm scint}$ regime, we used the simulations to calibrate a Gamma model for the recovered $\nu_{s}$ and we demonstrate that it provides reasonable estimates of the measurement uncertainties. We then applied this model to the observational data to infer the posterior distribution of the true $\nu_{s}$ with the uncertainties determined from its 16th and 84th percentiles, corresponding to the 68% credible interval.

- When multiple independent spectra from a single source are available, averaging their ACFs improves the stability of the recovered scintillation bandwidth. This improvement is particularly important at low $N_{\rm scint}$, where individual measurements show the largest scatter. As more ACFs are included in the average, the recovered scintillation bandwidth progressively approaches the known input value, demonstrating the advantage of this approach for repeating FRBs.

- Applying the averaging approach to the Effelsberg UBB observations of FRB 20240114A produces a more stable ACF than those obtained from individual bursts. In UBB Band 2, the weighted average ACF yields $\overline{\nu}_{s}\simeq 17.50$ MHz at 2.2645 GHz, in good agreement with the NE2025 prediction at the same frequency. A two-Lorentzian model may provide a more suitable description; however, the exact modelling is left for future work. Here, we limit our analysis to demonstrating the stability of the weighted-average ACF as a basis for further investigation.

- We further find that the recovered modulation index approaches the expected value of $m\simeq 1$ as $N_{\rm scint}$ increases, while a limited number of scintles leads to larger scatter and values that are systematically lower than unity.

Overall, our results demonstrate that the number of scintles within the available bandwidth is a key factor in the reliable measurement of scintillation frequency scales in FRBs. For individual bursts, the FSE could provide a practical uncertainty estimate when a sufficient number of scintles is present, with our simulations favouring $\eta\simeq 0.05$–$0.06$. At low $N_{\rm scint}$, where the FSE becomes unreliable, we instead use a simulation-calibrated Gamma prescription to account for the scatter in the recovered $\nu_{s}$. The resulting credible intervals are broader than the formal least-squares uncertainties and provide a more realistic estimate of the measurement uncertainty. We note that the uncertainties discussed here are systematic and do not include the contribution from thermal noise, which would introduce an additional uncertainty. For repeating FRBs, averaging multiple independent ACFs improves the recovery of $\overline{\nu}_{s}$, while bootstrap resampling provides a natural way to estimate the uncertainty when bursts span different bandwidths. Our results suggest that this framework could be useful for future FRB observational studies, where its application will help assess its effectiveness across different observing conditions and scintillation regimes.

Figure 11: Modulation index $m$ as a function of the number of scintles, $N_{\rm scint}$, measured from the 1500 individual simulated realizations. The violin plots show the distribution of the modulation index across the realizations for each $N_{\rm scint}$, while the black-edged markers indicate the mean value of each distribution. The dashed horizontal line marks the expected value $m=1$ for fully modulated scintillation. The distributions become progressively narrower with increasing $N_{\rm scint}$, with the mean modulation index approaching unity.

###### Acknowledgements.

This work is based on observations with the 100-m telescope of the MPIfR (Max-Planck-Institut für Radioastronomie) at Effelsberg. The authors thank Dr. Alex Kraus for scheduling observations with the new UBB receiver. The Effelsberg UBB receiver and EDD backend system are developed and maintained by the Electronics Division at the MPIfR. The authors thank Robert A. Main and Sachin Pradeep E.T. for insightful discussions and valuable input. LN acknowledges Robert Reischke for providing useful tools, and Adarsh Bathula for constructive feedback on the scintillation modelling approach, additional tests, and complementary analyses. LN also thanks R. Shannon, C. James, and A. Deller for their suggestions and interest in this work as well as her colleagues in the Lise Meitner Research Group for stimulating discussions and comments. We sincerely thank the referee for the positive feedback and valuable suggestions that helped improve the manuscript. LGS is a Lise Meitner Research Group Leader and acknowledges funding from the Max Planck Society.

## Appendix A Simulation method

We assume a two-dimensional Gaussian amplitude distribution over a thin screen and sample it uniformly with random points within a disk of three standard deviations. The amplitude distribution represents the long-time ensemble average distribution while the points represent the discrete scattered images that are visible at a given time. When the two-dimensional angular position $\boldsymbol{\theta}$ of $N$ number of images is expressed in units of the standard deviation of the Gaussian amplitude distribution, the electric field can be computed as

$$E(\nu)=\sum_{n}^{N}\exp\left(-\frac{1}{2}\boldsymbol{\theta}_{n}^{2}+i\phi_{n}+i\frac{\nu}{\nu_{s}}\boldsymbol{\theta}_{n}^{2}\right)$$

where $\phi_{n}$ are uncorrelated random phases drawn uniformly from $[0,2\pi)$. In this formulation, the computation is numerically simple.

The scintillation bandwidth $\nu_{s}$ can be set without having to start from physical parameters like the screen’s distance, which are usually unknown. The canonical notation is recovered by inserting the scintillation bandwidth in terms of the speed of light $c$ and the effective distance $D_{\text{eff}}$:

$$\nu_{s}=\frac{c}{\pi D_{\text{eff}}\theta_{s}^{2}}$$

where $\theta_{s}$ is the standard deviation of the Gaussian amplitude distribution.

### A.1 Derivation of Lorentzian ACF

The spectral ACF is defined by the average multiplication of intensities at two frequencies $\nu_{1}$ and $\nu_{2}$ that are separated by a fixed frequency lag $\Delta\nu$ and that are each divided by the expectation value of the intensity:

$$\text{ACF}(\Delta\nu)=\frac{\left\langle I(\nu_{1})I(\nu_{2})\right\rangle}{\langle I\rangle^{2}}-1$$

Simplifying $I=|E|^{2}$ because all proportionality constants cancel out, we obtain

$$\langle I(\nu)\rangle=\left\langle E(\nu)\bar{E}(\nu)\right\rangle$$

where $\bar{E}$ is the complex conjugate of $E$.

In the limit of many images, each small region in the screen contains many images, such that the random phase factors of all the images in a small region add to a complex Gaussian random variable $f$:

$$f(\boldsymbol{\theta})=\sum_{m}\text{e}^{i\phi_{m}}$$

where $\phi_{m}$ are the phases of the individual images in a small region around $\boldsymbol{\theta}$. Expressed in the continuous limit, the electric field becomes

$$E(\nu)=\int f(\boldsymbol{\theta})\exp\left(-\frac{1}{2}\boldsymbol{\theta}^{2}+i\frac{\nu}{\nu_{s}}\boldsymbol{\theta}^{2}\right)\,\text{d}^{2}\theta$$

Again, constant factors cancel out. Furthermore, $f$ is uncorrelated at different locations in the screen, so we can define

$$\left\langle f(\boldsymbol{\theta})\bar{f}(\boldsymbol{\theta}^{\prime})\right\rangle=\delta^{(2)}(\boldsymbol{\theta}-\boldsymbol{\theta}^{\prime})$$

Now we can compute the expectation value $\langle I\rangle$:

$$\begin{split}\langle I(\nu)\rangle&=\int\exp\left(-\boldsymbol{\theta}^{2}\right)\,\text{d}^{2}\theta\\ &=\pi\end{split}$$

The main term of the ACF contains four integrations over the screen:

$$\begin{split}\left\langle I(\nu_{1})I(\nu_{2})\right\rangle=\left\langle E(\nu_{1})\bar{E}(\nu_{1})E(\nu_{2})\bar{E}(\nu_{2})\right\rangle\end{split}$$

This expression leads to an expectation value that can be separated via the complex Isserlis theorem:

$$\begin{split}\left\langle f(\boldsymbol{\theta})\bar{f}(\boldsymbol{\theta}^{\prime})f(\boldsymbol{\theta^{\prime\prime}})\bar{f}(\boldsymbol{\theta}^{\prime\prime\prime})\right\rangle=&\left\langle f(\boldsymbol{\theta})\bar{f}(\boldsymbol{\theta}^{\prime})\right\rangle\left\langle f(\boldsymbol{\theta^{\prime\prime}})\bar{f}(\boldsymbol{\theta}^{\prime\prime\prime})\right\rangle\\ &+\left\langle f(\boldsymbol{\theta})\bar{f}(\boldsymbol{\theta}^{\prime\prime\prime})\right\rangle\left\langle f(\boldsymbol{\theta^{\prime\prime}})\bar{f}(\boldsymbol{\theta}^{\prime})\right\rangle\end{split}$$

The first term leads again to Eq. 24 while the second term mixes the frequencies. Thus, we obtain

$$\text{ACF}(\Delta\nu)=\frac{1}{\pi^{2}}\left|\int\exp\left(-\boldsymbol{\theta}^{2}+i\frac{\nu_{1}-\nu_{2}}{\nu_{s}}\boldsymbol{\theta}^{2}\right)\,\text{d}^{2}\theta\right|^{2}$$

This integral can be solved by going to polar coordinates and integrating over the squared radial component:

$$\pi\int_{0}^{\infty}\exp\left(-r+i\frac{\nu_{1}-\nu_{2}}{\nu_{s}}r\right)\,\text{d}r=\frac{\pi}{-1+i\frac{\nu_{1}-\nu_{2}}{\nu_{s}}}$$

Finally, we derived

$$\text{ACF}(\Delta\nu)=\frac{1}{1+\left(\frac{\Delta\nu}{\nu_{s}}\right)^{2}}$$

The Fourier transform of the ACF is the power spectrum:

$$P(f)=\pi\nu_{s}\,\exp\!\left(-2\pi\nu_{\rm s}\,|f|\right)$$
