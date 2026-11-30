---
url: https://arxiv.org/abs/2611.10144v1
published: 2026-11-06T19:10:40+00:00
source: arxiv
domain: science
license: CC-BY-4.0
---

# Dataset Collections: Challenges of Large-Scale Data Aggregation in 3D Medical Image Datasets

The development of deep learning-based medical AI depends on high-quality annotated data. Yet, dataset creation remains constrained by the need for expert radiologist annotations, limiting curated datasets to relatively small cohorts. To overcome this limitation, recent efforts increasingly aggregate disparate public datasets into large-scale dataset collections. However, combining datasets at scale often obscures data provenance, introducing substantial risks of reuse propagation, unintended leakage, bias amplification and distorted data distributions. In this work, we study these problems on a massive collection of 565k 3D radiological images across 1034 public datasets and provide practical resources to address them. Firstly, we formalize dataset collections as a distinct paradigm in medical image analysis and characterize their structural challenges, including reuse propagation, duplication, and provenance fragmentation. Secondly, we perform a large-scale empirical study of duplication on this collection and demonstrate extensive exact and near-duplicate reuse across public datasets via perceptual hashing and manual tracing, identifying a lower bound of 118k duplicate pairs. We make the perceptual hashes publicly accessible for comparison through our website, providing researchers with a standardized reference for identifying potential overlaps and shared provenance. Thirdly, since hashing alone cannot detect all duplicates, we introduce MAP (Metadata for Aggregation and Provenance), a lightweight, portable metadata profile for documenting provenance, known overlaps, and deduplication decisions in dataset collections. Our contributions help dataset collections shift from coarse aggregations to reliable and provenance-aware data scaling mechanisms in medical image analysis. A web tool supporting our work is available at https://mic-dct.dkfz.de/.

## 1 Introduction

Medical image datasets are critical to the training of deep neural networks for tasks such as segmentation [1, 2], detection [3, 4], reconstruction [5, 6] and registration [7, 8], which form the backbone of pipelines for healthcare AI [9, 10, 11, 12, 13]. In particular, publicly available medical images have been critical to methodological development over the past decades. Deep learning in natural images has long leveraged large-scale datasets to achieve tangible benefits in representation learning. In contrast, in the early 2010s, a publicly available medical image dataset would commonly refer to a monolithic aggregation of medical images uniquely sourced from one or more clinics or hospitals, often with sample sizes in the order of tens to hundreds of samples, small enough for visual inspection. However, with the popularity of large-scale pretraining in natural computer vision [14], efforts followed to develop large-scale public datasets for medical image analysis.

One useful approach towards this was the simple aggregation of the aforementioned existing small-scale datasets to enable what we term as dataset collections in this work. Dataset collections have enabled massive data scaling for training deep neural networks in 3D medical image analysis [15, 16, 17, 18]. Training at scale has enabled powerful networks for tasks such as large-scale segmentation [19] and detection [20], lesion tracking [21, 22], prompted segmentation of medical structures [23, 24], visual question answering [25], and grounded 3D medical segmentation [26]. Yet, despite their strong benefits, dataset collections are heterogeneous datasets with implicit dependencies from a public data ecosystem and should not be treated as independent datasets.

While dataset collections enable scale (Table 1), they fundamentally alter the statistical structure of training data. In contrast to curated cohorts, collections inherit hidden dependencies across datasets, including duplicated samples, near-duplicates, and multi-hop reuse of underlying sources. These artifacts violate common assumptions of independence between training and evaluation data, inflate effective dataset size, and can lead to overly optimistic conclusions about model performance and scaling behavior (Section 2). Crucially, such issues are often difficult to detect post hoc, as dataset collections typically lack explicit documentation of data provenance (Section 3). As a result, the reliability of empirical findings derived from these collections becomes increasingly uncertain at scale without explicit tracking of provenance (Section 4).

In this paper, structured as in Fig. 1, we introduce dataset collections for medical images, and contrast their challenges against those of individual datasets and multi-center cohorts. We argue that post hoc deduplication is inherently incomplete, and that reliable use of dataset collections requires explicit provenance. Our contributions are as follows:

1.  Formalizing Dataset Collections. We formalize the concept of dataset collections as large-scale aggregations of existing datasets used to enable training at scale in medical AI. We distinguish them from curated multi-center cohorts and identify fundamental challenges arising from this paradigm, including issues of data provenance, duplication, and implicit dependencies between datasets. We further analyze how these factors impact both model development and evaluation.

2.  Large-Scale Empirical Analysis via Perceptual Hashing. To systematically study these challenges, we construct a large-scale dataset collection comprising 565k 3D medical images. Using perceptual hashing, we uncover extensive duplication and multi-hop relationships across constituent datasets, revealing a high degree of structural entanglement. To facilitate reproducibility and external validation, we make our hashes available for public comparison.

3.  Minimal Provenance Metadata and Tooling. We propose a lightweight metadata profile (MAP) for documenting provenance in dataset collections, capturing key attributes such as data origin, composition, and processing. To support adoption, we provide a web-based tool that assists dataset authors in constructing such metadata while enabling automated comparisons against our perceptual hash database. This framework offers a practical pathway toward improving traceability and responsible use of dataset collections in medical AI, and can be used both prospectively and retrospectively.

Scope and Positioning. We do not aim to exhaustively enumerate all duplication in medical imaging data (Fig. 3) or to list every available dataset collection (Table 1). Instead, we formalize the concept of dataset collections, providing examples to distinguish them from existing use cases, and study their challenges through a large-scale analysis of $\sim$565k 3D images. As practical steps, we evaluate perceptual hashing for overlap detection while making the hashes publicly accessible for comparison through our website, and introduce a minimal, portable provenance metadata profile for dataset collections (Fig. 2).

Figure 1: Dataset Collections in Medical Image Analysis. Large-scale medical datasets are increasingly dataset collections formed through the aggregation of images, labels and metadata from multiple sources. However, limited provenance can introduce hidden dependencies and duplicates. In this paper, we (1) highlight the risks of dataset reuse, (2) detect duplicates via perceptual hashing, (3) document provenance through structured metadata profiles, and (4) provide associated tooling through a web-based platform (Appx. A).

## 2 Dataset Collections: Structure, Provenance, and Challenges

Dataset collections do not merely represent one large dataset made from many small datasets. They can be thought of as aggregations of nodes in the open data ecosystem of medical image analysis (Fig. 3). The objective of dataset collections in medical image analysis is to enable training at scale, which may be supervised [16, 27], semi- or self-supervised [28, 29], followed by evaluation via task-specific fine-tuning [15, 30, 18] or direct inference [27, 16, 21]. Such collections systematically aggregate data from multiple geographies, demographics, study types (screening vs diagnostic), scanner types, licenses, etc., levying a massive coordination burden on authors. While issues of provenance and deduplication are often addressed on a per-collection basis, it is often not done in a manner that can be trivially replicated downstream. This is exacerbated by increasing scale over the last half decade (Table 1), with collections increasing from 1k images to more than 300k. We discuss points of interest, as well as issues with dataset collections, while acknowledging the correlations between these points.

Distinction from Multi-Center Cohorts. Dataset collections are aggregations of publicly or privately available datasets, usually constructed to enable scaling of AI training. They share similarities with multi-center datasets and cohorts (e.g., PI-CAI [31], TotalSegmentator [32], PANORAMA [33]), and may even appear to provide broad coverage owing to the use of multiple data sources. But they are distinct in that they typically aggregate pre-existing public datasets or collections, and are primarily intended for scaling AI training, rather than being carefully curated with explicit inclusion criteria, study design, and population definitions for rigorously designed clinical studies as enabled by multi-center cohorts.

Data Provenance in Collections. Provenance of a data object refers to its origin, modification, and usage over time [34]. Data provenance is a key component of reliable clinical decision-making [35] and the development of medical AI [36, 37, 38], the lack of which can lead to cascades of studies built on unreliable models [39]. The FAIR principles emphasize the importance of provenance as part of data stewardship [40], and similarly, the EU Medical Device Regulation (MDR) emphasizes documentation of data used for validation and verification in clinical systems [41]. More recently, Chapter III, Section 2, Article 10 of the EU Artificial Intelligence Act [42] codifies requirements for data governance in high-risk AI systems (which may include medical AI), explicitly emphasizing data collection processes and the origin of data. However, dataset collections often do not actively address provenance, as their primary goal is typically large-scale data aggregation for model training. As a result, the burden of establishing provenance is implicitly shifted to end users, who must infer data origins, preprocessing steps, disease states, and inclusion criteria. With the growing scale and complexity of dataset collections, this process is increasingly infeasible, motivating the need for explicit mechanisms to ensure provenance and support reliable use of collections in AI development.

Table 1: The Rapid Growth of Dataset Collections in 3D Medical Image Analysis. Dataset collections have grown massively leveraging disparate public sources, while standard datasets are released through a unified curation pipeline at a slower pace. We conduct our analysis on one of the largest collections to date with $\sim$565k images from 1034 individual datasets (Section 3).

Dataset Year Modality Category Scale Composition Provenance PI-CAI [31] 2023 MRI Multi-Center $\sim$1.5k 4 Centers - CT-RATE [43] 2026 CT Single-Center $\sim$25k 1 Center - Abd.CT-1K [44] 2020 CT Collection $\sim$1k 6 Datasets Limited FLARE21 [28] 2021 CT Collection $<$1k 2 Centers Limited ULS23 [45] 2023 CT Collection $\sim$10k 14 Datasets Limited FLARE23 [46] 2023 CT Collection $\sim$4k 50 Centers Limited Abd.Atl.1.0 [29] 2023 CT Collection $\sim$5k 20 Datasets Limited FLARE24 [47] 2024 CT Collection $\sim$10k Unpublished Limited Abd.Atl.1.1 [48] 2024 CT Collection $\sim$10k 88 Centers Limited FLARE25 [49] 2025 CT Collection $\sim$10-20k Unpublished Limited CADS [16] 2025 CT Collection $\sim$22k 42 Datasets Filenames FOMO60k [50] 2025 MRI Collection $\sim$60k 16 Datasets Limited OpenMind [15] 2025 MRI Collection $\sim$114k 800 Datasets Filenames FOMO300k [30] 2025 MRI Collection $\sim$300k 37 Datasets Limited Our Collection 2026 Mixed Collection $\sim$565k 1034 datasets Section 3

Figure 2: Structural Provenance Documentation via Metadata Profiling. (A) Provenance is currently reconstructed manually from papers, websites, notes and correspondence, and documented ad hoc across heterogeneous tools. (B) We screen dataset collections for overlap by perceptual hashing against a reference hash database (Section 3) and record provenance and deduplication decisions as structured, machine-readable MAP metadata (Section 4).

The Structural Problem of Repeated Samples. A central consequence of limited data provenance in dataset collections is the repeated reuse of datasets and, in many cases, individual data samples. As collections grow through multi-source aggregation, implicit relationships between datasets emerge, often leading to duplicated or near-duplicated samples across sources. This violates the assumption that samples are independently drawn and inflates the effective size of the dataset.

A useful way to understand this phenomenon is to view dataset reuse as a directed graph $G=(V,E)$, where nodes signify datasets and directed edges encode reuse, containment, or derivation. In this view, dataset collections are not flat unions of independent sources, but reuse graphs in which dependencies propagate along edges and accumulate across paths. The public medical image ecosystem has been driven by substantial effort from individual teams, each with their own data release strategies. Over time, this has led to the emergence of multi-hop relationships between datasets, whether through successive versions of a dataset (e.g., BraTS, which has been reused, reannotated, and updated over a decade [51]) or through overlapping datasets released under different names (e.g., LiTS [52] and MSD03 [53]). At current scales, such dependencies are difficult to detect, particularly when datasets are repeatedly aggregated across multiple stages (e.g., MSD $\rightarrow$ AbdomenCT1k $\rightarrow$ CADS). As a result, dataset collections may contain fewer unique samples than their nominal size suggests, with direct implications for both model training and evaluation. We highlight two interesting cases below:

- Case 1: Multi-path reuse. A source dataset may be reused along multiple outgoing edges in the reuse graph. For example, both FLARE23 [46] and DAP-Atlas [54] include AutoPET [55]. This creates a shared upstream dependency, meaning that training on one collection and evaluating on the other may violate independence assumptions unless the overlap is explicitly handled.

- Case 2: Multi-hop dependencies. Dependencies may also propagate across multiple edges. For example, AbdomenCT1k [44] aggregates KiTS19 [56], LiTS/MSD03-Liver, MSD07-Pancreas, MSD09-Spleen [53, 52], and NIH Pancreas [57]. However, LiTS also appears in CT-ORG [58], and both CT-ORG and AbdomenCT1k are later included in AbdomenAtlas1.1 [48]. This illustrates how overlapping lineage can arise even in carefully curated collections, and why safe inclusion has required and continues to require substantial manual provenance tracking by dataset authors.

In our analysis of a dataset collection comprising 565k 3D volumes (Section 3) using perceptual hashing (Algorithm 1), we detect at least 118k duplicate pairs, involving 65k images. This scale of duplication provides empirical evidence that reuse relationships are both widespread and structurally non-trivial. The resulting reuse graph, visualized in Fig. 3, reveals a dense web of interdependencies across datasets, highlighting how duplication arises not only from direct reuse but also through multi-hop and multi-path relationships. These observations underscore the difficulty of resolving such overlap post hoc and motivate the need for systematic approaches to make dataset provenance explicit.

Challenges of Dataset Collections. Building on the above, we outline key challenges that dataset collections introduce for model training and medical studies.

- Breakdown of Scaling Laws. Research into scaling laws assumes that performance, $f(x)$, improves predictably with increasing scale ($x$) in terms of data, model size, and compute, often expressed as a power-law relationship, $f(x)=\alpha x^{\beta}$ [59, 60, 61]. This has also recently been explored in medical image analysis [62, 63, 64]. However, there is evidence of different scaling behavior in the absence of independent and identically distributed (i.i.d.) data (e.g., underrepresented concepts in synthetic text-to-image data [65]). Dataset collections with a lack of provenance guarantees can therefore lead to misleading conclusions about data efficiency, model capacity, and generalization in scaling law studies due to duplication. This is particularly problematic if such studies govern the future construction of larger medical image datasets, which is an expensive endeavor.

- Implicit Bias Amplification. Bias in AI models for medical image analysis refers to systematic differences in model behavior arising from imbalances or confounding factors in the data (e.g., certain scanners, institutions, or patient demographics) [66, 67, 68, 69, 70]. Unmitigated biases can reinforce subgroup performance disparities [71] or lead to shortcut learning [72, 73]. Dataset collections of increasing size with limited provenance increase the likelihood that certain subgroup-specific patterns are overrepresented in the training data, thereby distorting the data distribution and amplifying implicit biases. Such aggregation introduces multiple sources of bias, including selection bias (systematic differences in cohort inclusion criteria), label bias (inconsistencies in annotation protocols or ground truth definitions) in case existing labels are re-used [19], and prevalence bias (shifts in class distributions across datasets). This effect is further exacerbated when knowledge from such models is propagated downstream (e.g., pseudo-labeling [74, 29] or zero-shot inference [32]).

- Overestimated Robustness Measures. Large curated multi-center cohorts [31, 33, 75] often explicitly ensure traceability of data sources and controlled distributional coverage to support studies of algorithmic robustness [76]. Dataset collections, in contrast, are designed primarily to increase training scale. While measuring robustness at scale is critical to developers and medical AI vendors, caution should be exercised in replacing such cohorts with collections, as apparent dataset diversity in collections does not necessarily correspond to independent or controlled distributions.

- Limited Diversity Leads to Performance Saturation. Foundation models in medical image analysis have been enabled by aggressive data scaling [77, 78]. However, there is an increasing body of research suggesting that data diversity plays a critical role in efficient training [79]. This has recently been explored in biomedical image analysis [80, 81], with findings indicating that diversity, rather than raw dataset size alone, governs performance gains. Dataset collections with limited provenance run the risk of aggregating data without equivalently increasing diversity. Duplication collapses the effective number of samples in the dataset [82], thereby leading to premature performance saturation in models trained on such data, despite continued increases in nominal dataset size.

- Unintended Data Leakage. The independence between training and evaluation sets is fundamental to reliable empirical assessment [83]. Dataset collections constructed from multiple sources can induce implicit connections between training and evaluation data through shared or duplicated samples. This is particularly problematic when – A) collections involve multiple and multi-hop aggregations (e.g., Dataset A $\rightarrow$ B $\rightarrow$ C and Dataset A $\rightarrow$ D) as seen in Fig. 3, where tracking overlaps becomes harder, and B) dataset collections increasingly exhaust public datasets, so the pool of publicly available non-overlapping evaluation datasets shrinks [16]. As a result, the risk of violating independence assumptions between training and evaluation sets increases, leading to overestimation of robustness, unreliable effect sizes, and misleading comparisons across methods. Furthermore, standard validation strategies such as cross-validation within dataset collections [84] become unreliable unless duplication is explicitly controlled, as folds may inadvertently share duplicated samples.

## 3 Data Deduplication: An Imperfect Solution to an Ill-Posed Problem

A natural response to hidden overlap in dataset collections is to attempt deduplication after the collection has already been assembled. In principle, this appears straightforward: if duplicated or reused samples can be detected, they can be removed or at least flagged before model development and evaluation. In practice, however, post hoc deduplication is an imperfect solution to an ill-posed problem. Public medical imaging datasets often lack stable cross-dataset identifiers, explicit lineage information and details about imaging data handling, including transformations like intensity clipping, resampling or cropping.

This ambiguity means that deduplication cannot be reduced to a single well-defined operation. Exact file-level deduplication, using cryptographic checksums such as MD5 or SHA-family hashes for example, is useful when the same file is redistributed without modification. However, these hashes are intentionally sensitive to any change in the input: even a minor alteration in metadata, compression, orientation, voxel spacing, or file encoding can produce a completely different hash value.

In this work, we use perceptual hashing as a lightweight mechanism for large-scale duplicate screening. The method is designed to detect exact and near-exact image-level reuse while tolerating small changes that would break cryptographic hashes. This makes it well-suited as a first-pass tool for dataset collections: it is computationally inexpensive, produces compact representations that can be shared without distributing the underlying medical images, and enables efficient similarity search over hundreds of thousands of volumes. However, its outputs should be interpreted conservatively as candidate evidence of overlap, not as proof of complete lineage reconstruction.

### 3.1 Perceptual Hashing

Perceptual hashing maps an image to a compact representation that preserves coarse visual similarity rather than exact file identity [85, 86]. This differs fundamentally from cryptographic hashing: cryptographic hashes are designed so that small input changes produce unrelated outputs, a property that is essential for integrity verification, but poorly matched to duplicate detection under benign preprocessing. Perceptual hashes, by contrast, are designed so that visually similar inputs produce identical or nearby hash codes. Similarity can then be measured by comparing hashes, commonly using Hamming distance for binary hash vectors.

Our perceptual hash calculation is inspired by the average-hash family of methods described by Krawetz [87], but adapted to volumetric medical images. Given a 3D image $I$, we first resample it to a fixed $16\times 16\times 16$ grid, producing $I_{r}$. We then compute the global median intensity $m$ of the resampled image and encode each voxel according to whether it lies above or below this median. The resulting binary volume is flattened into a fixed-length hash.

This procedure intentionally discards high frequency details and intensity scales, making it robust to transformations typically used in data processing pipelines, such as intensity clipping, while being substantially cheaper than registration-based or learned similarity methods. To detect duplicates we compute the 4096-dimensional perceptual hashes for all eligible images and combine the resulting binary vectors into a single shared hash matrix. This matrix is indexed with an Annoy approximate nearest-neighbor index with 1024 trees [88], enabling an efficient large-scale similarity search across the full dataset collection without exhaustive pairwise comparison. Candidate matches are retrieved from the ANN index and evaluated by Hamming distance, after which duplicate and near-duplicate image pairs are defined using configurable distance thresholds. The resulting duplicate graph is then summarized at dataset level and used to generate filtered edge tables, statistics, and stricter low-distance analyses. The hash similarity search is also summarized in Algorithm 1 (Appx. B).

The main advantage of this approach is its simplicity. It does not require access to patient identifiers, DICOM headers, scanner metadata, or original acquisition records. It can be computed locally, shared as compact binary signatures, and compared against a reference database without exposing the original medical images. This makes perceptual hashing useful as a lightweight, privacy-conscious screening tool for dataset collections. Importantly, the method is more tolerant than cryptographic hashing: two images that differ only by minor preprocessing may still produce hashes with small Hamming distance, whereas their cryptographic hashes would be unrelated.

### 3.2 Results

Figure 3: Cross-dataset overlap network revealed by exact and near-duplicate 3D medical images. Each node represents a public dataset or dataset collection, and edges connect datasets that share at least one image pair with perceptual Hamming distance $\leq 100$ or identified through dataset-specific deduplication and manual overlap tracing. Node size indicates the number of images in a dataset, edge size indicates the number of duplicate links associated with a dataset, and shaded regions denote connected components in the overlap graph. The largest component contains 107 datasets, including widely reused datasets and collections such as AMOS, KiTS, and AbdomenAtlas, illustrating that public dataset collections are not independent flat unions but part of a densely connected reuse ecosystem. Because perceptual hashing detects visual identity rather than causal lineage, edges should be interpreted as evidence of image-level overlap rather than complete provenance relationships.

We collected a total of 1034 datasets from public sources, including TCIA, OpenNeuro, Huggingface, grand-challenge and Kaggle, collectively comprising a total of 564,885 3D volumes. Of these, 782 datasets come from OpenNeuro; for the dataset-level analysis, we treat them as a single dataset, which gives 253 datasets. A detailed overview of all datasets can be found in Appx. G. Out of these, we identified a total of 118,487 duplicate pairs. Perceptual hashing (Hamming distance $\leq 100$) found 56,051 of them, including 44,727 exact duplicate pairs (Hamming distance 0). Another 62,436 duplicate pairs were identified using dataset-specific modifications of the deduplication algorithm, such as intensity clipping, and manual tracing of dataset overlaps. Overall, 64,888 volumes have at least one duplicate; deduplication removes 40,635 duplicated copies and leaves 524,250 unique volumes, a reduction in effective dataset size of 7.2%.

Fig. 3 visualizes the connections between public datasets and dataset collections. In total, we find at least partial overlaps for 136 of the 253 datasets. We identify multiple clusters, with the main cluster comprising a total of 107 datasets, including popular datasets like AMOS [89], KiTS [56, 90] and LiTS [52] and collections such as AbdomenCT-1K [44], FLARE [46] and AbdomenAtlas [48, 27]. The remaining smaller clusters mainly correspond to multiple iterations of challenges, reuse of data in different challenge tasks, and the OpenNeuro ecosystem.

### 3.3 Validation & Limitations

Manual validation. We manually validated the duplicate detection on 5,000 image pairs, using stratified pairwise distance-based random sampling: 1,000 pairs were sampled randomly below the threshold (Hamming distance $<100$), which the pipeline flags as duplicates, and 4,000 pairs above it (Hamming distance $>100$), which it does not flag. Each pair consists of an image and its top-1 candidate from the ANN search, and each pair was labeled manually as duplicate or non-duplicate. Of the flagged pairs, 989 were true duplicates (positive predictive value, PPV, 0.99); of the unflagged pairs, 3,026 were indeed no duplicates (negative predictive value, NPV, 0.76), while 974 were duplicates missed at this threshold, many of them different reconstructions or contrast phases of the same scan (Appx. C). These findings suggest that, at the chosen threshold, perceptual hashing yields precise duplicate candidates but has limited recall, likely underestimating the full extent of provenance-related duplication, in particular for less similar pairs. We deliberately chose this low threshold so that detected duplicates are reliable, which makes the number of detected duplicates a lower bound on the true number of duplicates. Depending on the use case, the threshold can be adapted to balance false negatives and false positives. More details can be found in Appx. C.

Looking Beyond Similarity. Perceptual hashing [91, 92] is a simple and scalable heuristic for detecting image-level duplication, but it has important limitations. Firstly, it is not invariant to transformations such as rotations, flips, cropping, padding, or changes in field of view. Secondly, the resulting hash depends on the image loading and preprocessing pipeline, including format conversion, orientation handling, and resampling. As a consequence, the same underlying scan may yield different hashes after seemingly minor processing changes. Thirdly, perceptual hashing is primarily sensitive to exact and near-exact duplicates and is not designed to identify semantically related but non-identical images. Formally, let $A$ denote an image and $\mathcal{T}(\cdot)$ a simple transformation such as cropping, resampling, or intensity normalization. Then, $\exists\ \mathcal{T}\ \text{s.t.}\ \mathrm{pHash}(\mathcal{T}(A))\neq\mathrm{pHash}(A),$ even though $\mathcal{T}(A)$ and $A$ may originate from the same underlying acquisition. We provide a more detailed analysis of the effect of transformations on hash similarity in Appx. D. Finally, image similarity alone does not establish provenance. Matches indicate potential overlap or reuse, but do not explain how images were derived, transformed, or redistributed across datasets. Deduplication can answer whether samples look similar, but not whether they are causally related, making it a lossy proxy for tracing data reuse. As a result, deduplication is inherently incomplete and cannot explain how data propagates across datasets, motivating the need for explicit provenance.

## 4 MAP: A Metadata Profile for Dataset Collections

Public medical imaging datasets rarely provide complete lineage information. As discussed in Section 2, large-scale collection curation substantially increases the burden on curators to track dataset provenance in a reusable and consistent manner. In practice, a curator may know the repository name, citation, or DOI of a dataset, but not the full history of how it was assembled. Datasets may represent direct institutional releases, subsets of prior datasets, relabeled versions, or aggregates of multiple public sources [93]. As collections are constructed through successive aggregation, the connection to the original point of acquisition is often weakened or lost. Consequently, deduplication is typically performed without reliable knowledge of which data points were reused, transformed, or republished. This leads to two key challenges: (i) duplicate detection becomes technically difficult in the absence of stable identifiers or consistent metadata, and (ii) even when overlaps are detected, the results are often incomplete and difficult to interpret.

To address this, we introduce MAP (Metadata for Aggregation and Provenance), a lightweight metadata profile for dataset collections, together with a web-based tool to support its practical use. MAP is designed to provide a simple, machine-readable representation of dataset provenance, reuse, and deduplication decisions, without imposing the overhead of comprehensive metadata standards. In contrast to narrative documentation frameworks such as Datasheets for Datasets [94], which emphasize descriptive transparency, MAP focuses on structured provenance and reuse relationships, enabling scalable analysis of dependencies across dataset collections.

Figure 4: The MAP Profile can be fragmented into 7 constituent areas (Appx. E). Notably, the Source Dataset section encodes provenance, while Duplicate Handling makes the efforts of the authors transparent regarding their work in handling repeated samples. Finally, Preprocessing Steps clarifies the modifications made to the source images in the collection for downstream reference.

Rationale and Structure. Dataset collections are evolving compositions of datasets with implicit and often undocumented reuse relationships. In the absence of explicit provenance, these relationships remain latent, making it difficult to determine whether datasets are independent, partially overlapping, or derived from one another. This ambiguity directly undermines the interpretation of training scale, evaluation protocols, and reported generalization. Therefore, instead of proposing a comprehensive metadata standard such as [95], we ask a more constrained question – What is the minimal information required to make reuse, overlap, and lineage explicit at scale?

As illustrated in Fig. 4, the resulting MAP profile is a structured, machine-readable representation of dataset-level provenance, designed around five principles: (i) minimal, capturing only information that affects reuse interpretation; (ii) simple, enabling lightweight creation and export as JSON; (iii) structure-agnostic, independent of dataset organization; (iv) traceability-first, prioritizing lineage and reuse relationships; and (v) adoptable, requiring minimal overhead for dataset curators and researchers. Concretely, MAP encodes provenance at two levels. At the collection level, it records identifiers, constituent datasets, overlap assessments, and deduplication practices. At the dataset level, it records dataset identity, reuse type (full, partial, subset), derivation relationships, key transformations, and licensing and citation metadata. This structured representation exposes dependencies that are otherwise implicit, enabling systematic analysis of dataset reuse and supporting more reliable utilization of large-scale dataset collections, both existing and in the future (Section E.4). A detailed description of fields and associated data types is available in Appx. E.

Implementation and Portability. The MAP profile is accompanied by a web-based platform (Appx. A) for analyzing and documenting dataset collections and their deduplication processes. The platform provides visibility into existing collections, including their constituent datasets, detected overlaps, and applied deduplication strategies, and enables similarity-based inspection through a reference database of $\sim$526k perceptual hashes derived from public datasets from Section 3. This already allows users to compare their own data against a standardized baseline to identify potential overlap and shared provenance. Within this workflow, MAP serves as a lightweight, machine-readable disclosure layer: users can further populate the profile via a guided interface and export it as structured JSON for publication alongside collections. The profile is also portable, capturing provenance with fields that can be readily integrated into existing metadata frameworks (e.g., VIDS [96]).

## 5 Conclusion

We formalize dataset collections as a distinct concept in medical image analysis and show that large-scale aggregation introduces challenges through repeated reuse and hidden dependencies. Using perceptual hashing, we reveal widespread reuse relationships across public datasets and make $\sim$526k hashes publicly accessible for comparison through our website. Finally, we introduce MAP, a lightweight metadata profile for provenance in dataset collections, to support their reliable use in large-scale medical AI.

## Acknowledgments and Disclosure of Funding

#### Funding.

This work was supported by the Helmholtz Association under the Helmholtz Foundation Model Initiative (HFMI), project “The Human Radiome Project” (THRP) (Y.K., C.U., K.G.). This work was supported by the Helmholtz Association under the joint research program “HIDSS4Health – Helmholtz Information and Data Science School for Health” (Y.K., N.D., B.K.). This work was supported by HELMHOLTZ IMAGING, a platform of the Helmholtz Information & Data Science Incubator (M.R., T.W., K.G., R.S., S.E., K.-C.K., D.T., S.Z., D.Z., F.I.). This work was supported by HELMHOLTZ METADATA COLLABORATION (HMC), a platform of the Helmholtz Information & Data Science Incubator (H.H., A.D., S. Dvoretskii, L.K., M.N.). Funded by the Deutsche Forschungsgemeinschaft (DFG, German Research Foundation) – Project number 402688427 (Y.K.). Funded by the Deutsche Forschungsgemeinschaft (DFG, German Research Foundation) – Project number 410981386 (M.B.). This work was supported by the Medical Informatics Initiative project “PrivateAIM” (01ZZ2316M) (E.S.). This work was supported by NUM 3.0 (01KX2524) (B.H., P.S.). This work was supported by NUM 2.0 (01KX2121) (B.H.). This work was supported by the NCT Heidelberg Image Data Analysis Infrastructure (IDAI) (R.S., D.B., B.K., F.I.). This work was supported by the German Cancer Consortium (DKTK, Strategic Initiative Joint Imaging Platform) (K.E., J.K.). This work was supported by the European Union project EUCAIM (101100633) (K.E.). This work was supported by the Google PhD Fellowship Program (M.R.).

#### Dataset acknowledgments.

Data used in this work were obtained from The Cancer Imaging Archive (TCIA) [97], supported by the National Cancer Institute. Data used in this publication were generated by the National Cancer Institute’s Cancer Moonshot Biobank. Data used in this publication were generated by the National Cancer Institute Clinical Proteomic Tumor Analysis Consortium (CPTAC). The results shown here are in whole or part based upon data generated by the TCGA Research Network: http://cancergenome.nih.gov/. The authors acknowledge the National Cancer Institute and the Foundation for the National Institutes of Health, and their critical role in the creation of the free publicly available LIDC/IDRI Database used in this study. The COVID-19-AR collection has been funded in whole or in part with federal funds from the National Center for Advancing Translational Sciences UL1 TR003107 and the National Cancer Institute, Contract No. 75N91019D00024, Subcontract 20X023F. The QIN-PROSTATE-Repeatability data were collected and shared with support from award U01 CA151261, PI Fiona Fennessy. The QIN-SARCOMA data were collected and shared with support from award U01 CA154602, PI Wei Huang. Data used in this work were obtained from the Human Tumor Atlas Network (HTAN) [98]; collection of the HTAN-HMS and HTAN-OHSU images was supported by NCI grants U2CCA233262, U2CCA233280 and U24CA233243. The imaging and associated clinical data downloaded from MIDRC (The Medical Imaging and Data Resource Center) and used for research in this publication was made possible by the National Institute of Biomedical Imaging and Bioengineering (NIBIB) of the National Institutes of Health under contract 75N92020D00021 and through The Advanced Research Projects Agency for Health (ARPA-H). The views and conclusions contained in this document are those of the authors and should not be interpreted as representing the official policies, either expressed or implied, of the U.S. Government. We thank Istanbul Medipol University Mega Hospital for providing the CT-RATE data, and we acknowledge the providers of the AbdomenAtlas dataset. Visible Human Project images courtesy of the U.S. National Library of Medicine. The MRISegmentator-Abdomen data were provided by the NIH Clinical Center (https://nihcc.box.com/s/zbrocs18g9ctrl0gb4n3hq7dlotpuwg5) [99]. Data were provided in part by OASIS-1: Cross-Sectional: Principal Investigators: D. Marcus, R. Buckner, J. Csernansky, J. Morris; P50 AG05681, P01 AG03991, P01 AG026276, R01 AG021910, P20 MH071616, U24 RR021382 [100]. We acknowledge the RibFrac project teams [101, 102]. Data used in this publication were obtained as part of the Brain Tumor Segmentation (BraTS) Challenge project through Synapse ID: syn53708249. The SegTHOR database is endorsed by the Centre Henri Becquerel (CHB), Rouen, France. The VALDO Task 2 data include data of the ALFA Study. We acknowledge the funding sources of the VALDO data: the Wellcome Trust (082464/Z/07/Z), the British Heart Foundation (SP/07/001/23603, PG/08/103, PG/12/29/29497 and CS/13/1/30327), Erasmus MC University Medical Center, the Erasmus University Rotterdam, the Netherlands Organization for Scientific Research (NWO) Grant 918-46-615, the Netherlands Organization for Health Research and Development (ZonMW), the Research Institute for Disease in the Elderly (RIDE), the European Union Seventh Framework Programme (FP7/2007–2013) under grant agreement No. 601055, VPHDARE@IT, and the Dutch Technology Foundation STW. Data were provided in part by the Brain Genomics Superstruct Project of Harvard University and the Massachusetts General Hospital, (Principal Investigators: Randy Buckner, Joshua Roffman, and Jordan Smoller), with support from the Center for Brain Science Neuroinformatics Research Group, the Athinoula A. Martinos Center for Biomedical Imaging, and the Center for Human Genetic Research. 20 individual investigators at Harvard and MGH generously contributed data to the overall project. The OpenBHB data further include the IXI dataset (https://brain-development.org/ixi-dataset/) and data from ABIDE I and II; we acknowledge the funding sources of the contributing sites listed on the ABIDE pages (https://fcon_1000.projects.nitrc.org/indi/abide/). This data was obtained from the OpenNeuro database [103]. Its accession numbers are ds000007, ds000030, ds000031, ds000052, ds000101, ds000102, ds000117, ds000140, ds000148, ds000164, ds000168, ds000203, ds000204, ds000205, ds000213, ds000214, ds000216, ds000217, ds000218, ds000219, ds000220, ds000221, ds000222, ds000223, ds000224, ds000229, ds000231, ds000232, ds000234, ds000235, ds000236, ds000237, ds000239, ds000241, ds000243, ds000244, ds000245, ds000246, ds000247, ds000253, ds000254, ds001226, ds001357, ds001415, ds001761, ds001784, ds002080, ds002158, ds002232, ds002550, ds002634, ds002643, ds002898, ds003020, ds003382, ds003424, ds003823, ds003872, ds003900, ds003974, ds003988, ds004068, ds004285, ds004386, ds004627, ds004910, ds004926 and ds005003. The OpenNeuro datasets ds001420 and ds001421 originate from the Cimbi database. We thank the providers of the OpenNeuro datasets ds002422 (Ya. Panikratova, A. Tomyshev, E. Pechenkova and R. Vlasova), ds003469 (E. V. Pechenkova, Y. R. Panikratova, M. A. Fomina, A. D. Rumshiskaya, D. A. Bazhenova, L. A. Makovskaya, I. S. Lebedeva and V. E. Sinitsyn), ds003763 (O. R. Dobrushina, L. A. Dobrynina, G. A. Arina, M. V. Gubanova, A. V. Belopasova, E. S. Novikova, A. D. Suslina, E. I. Kremneva, E. V. Pechenkova and M. V. Krotenkova), ds003082 (J. Cote, J.-P. R. Falet, V. Tarka, Z.-E. Martinez-Moreno and E. de Villers-Sidani) and ds005279 (H. T. Wei, F. B. Faisal, T. Beck, C. Shao and J. A. Meltzer). The OpenNeuro dataset ds005234 is distributed under the CC BY license. We acknowledge the Canada First Research Excellence Fund “BrainsCAN” grant to Western University for the OpenNeuro datasets ds003433, ds003434, ds003438, ds003439, ds003440, ds003441, ds003442, ds003443, ds003444, ds003445 and ds003446 and cite www.newbi4fmri.com. The OpenNeuro dataset ds001415 is a product of dissertation research at the University of Oregon funded in part by NSF DDRI 1634086 and the Lewis Family Endowment. We acknowledge the core facility MAFIL supported by the Czech-BioImaging large RI project (LM2018129 and LM2023050 funded by MEYS CR), part of the Euro-BioImaging (www.eurobioimaging.eu) ALM and Medical Imaging Node (Brno, CZ), for their support with obtaining scientific data (OpenNeuro dataset ds004499). The QTAB project resource was produced as a result of i) the goodwill and contribution of 422 twin/triplet participants and their parents, ii) funding from the National Health and Medical Research Council, Australia (APP1078756) and the Queensland Brain Institute, University of Queensland, iii) access to several key resources, including the Centre for Advanced Imaging, the Human Studies Unit, Institute of Molecular Bioscience, and the Queensland Cyber Infrastructure Foundation, at the University of Queensland, local and national twin registries at the QIMR Berghofer Medical Research Institute and Twin Research Australia, as well as the many assessments made available by researchers worldwide, and iv) was established with the purpose of promoting the conduct of health-related research in adolescence.

#### Competing interests.

The authors declare no competing interests.

## Appendix A Web-based Platform to Support Hashing Analysis And MAP

To support practical adoption of MAP and large-scale provenance analysis, we provide a web-based platform accompanying this work. The platform provides three primary functionalities. Firstly, users can explore the analyzed dataset collection and inspect its structure, overlaps, and provenance relationships. Secondly, users can download a lightweight script to compute perceptual hashes locally on their own datasets and upload the resulting hashes for comparison against our reference database of public medical imaging datasets, enabling privacy-conscious duplicate screening without sharing the underlying medical images. Thirdly, users can generate MAP profiles for their own dataset collections through a guided interface, producing portable structured metadata documenting provenance, dataset composition, and deduplication practices. Together, these tools provide a practical workflow for scalable provenance analysis and transparent documentation of dataset collections.

The platform is publicly available at https://mic-dct.dkfz.de/.

## Appendix B Perceptual Hashing

The Perceptual hashing is explained in detail in Algorithm 1.

Algorithm 1 Perceptual hash similarity search with ANN indexing

1: Query images $\mathcal{Q}$, reference images $\mathcal{R}$, hash size $s$, ANN trees $T$, distance threshold $\tau$

2: Candidate similarity edges $\mathcal{E}$

3: function PerceptualHash($I,s$)

4:   $I_{r}\leftarrow\mathrm{Resample}(I;s,s,s)$ $\triangleright$ Resample to fixed $s\times s\times s$ grid

5:   $m\leftarrow\mathrm{median}(I_{r})$ $\triangleright$ Compute global intensity median

6:   return $\mathrm{flatten}\!\left(\mathbf{1}_{\{I_{r}>m\}}\right)$ $\triangleright$ Median-thresholded binary embedding

7: end function

8: $\mathcal{H}_{R}\leftarrow\emptyset$ $\triangleright$ Initialize reference hash set

9: for each image $I_{r}\in\mathcal{R}$ do

10:   $\mathcal{H}_{R}\leftarrow\mathcal{H}_{R}\cup\{\textsc{PerceptualHash}(I_{r},s)\}$ $\triangleright$ Encode reference images as hashes

11: end for

12: $\mathcal{A}\leftarrow\mathrm{BuildAnnoyIndex}(\mathcal{H}_{R};T)$ $\triangleright$ Build ANN index with $T$ random projection trees

13: $\mathcal{E}\leftarrow\emptyset$ $\triangleright$ Initialize set of matched pairs

14: for each image $I_{q}\in\mathcal{Q}$ do

15:   $h_{q}\leftarrow\textsc{PerceptualHash}(I_{q},s)$ $\triangleright$ Compute query hash

16:   $\mathcal{N}_{q}\leftarrow\mathrm{QueryANN}(\mathcal{A},h_{q})$ $\triangleright$ Retrieve candidate neighbors

17:   for each $(h_{r},I_{r})\in\mathcal{N}_{q}$ do

18:    $d\leftarrow\mathrm{Hamming}(h_{q},h_{r})$ $\triangleright$ Compute exact Hamming distance

19:    if $d\leq\tau$ then

20:      $\mathcal{E}\leftarrow\mathcal{E}\cup\{(I_{q},I_{r},d)\}$ $\triangleright$ Retain pair if within threshold

21:    end if

22:   end for

23: end for

24: return $\mathcal{E}$ $\triangleright$ Return thresholded similarity graph

Evaluation of the approximate nearest-neighbor search. Annoy returns approximate nearest neighbors and may therefore miss duplicates that an exhaustive search would find. To quantify this, we compared the ANN search of our pipeline (Algorithm 1) with an exhaustive Hamming search on a random sample of 50,000 of the images analyzed in this paper. For each sampled image, the exhaustive search determines the closest image from another dataset; 5,552 of the sampled images have such an image at a Hamming distance of at most 100, 4,909 of them with an identical hash. For 5,539 of these 5,552 images (99.8%), the ANN search also finds the closest image from another dataset.

## Appendix C Manual validation of perceptual hashing

Figure 5: Manual validation of the duplicate detection on 5,000 image pairs. The pairs were sampled separately below (1,000) and above (4,000) the Hamming distance threshold of 100 used in this work and labeled manually; all values are computed on this stratified sample and are conditional on the top-1 candidate of the ANN search. Shown are the PPV for thresholds below 100 and the NPV for thresholds of 100 and above, each estimated within one sampling stratum.

Fig. 5 shows PPV and NPV of the duplicate detection over the distance threshold. At the threshold of 100, the PPV is 0.99 and the NPV is 0.76: flagged pairs are almost always true duplicates, while about a quarter of the sampled pairs above the threshold are duplicates as well. Below the threshold, the PPV increases towards smaller distances (1.00 for identical hashes); above it, the NPV increases with the distance (0.86 at 200, 0.92 at 300), i.e., most missed duplicates lie at distances not far above the threshold. A further analysis of the false negative duplicates shows that they predominantly fall into three major categories:

1.  Transformed data: This category mainly includes cases, where data was modified using intensity clipping or (ROI-) cropping before inclduing it in a collection. We investigate the effects of such transformations further in Appx. D.

2.  Different contrast phases: Data from different contrast phases show visual similarity while shifting intensity statistics. While these are not strictly duplicates, they carry similar risks to exact duplicates, when it comes to training and evaluation. Consequently, we flagged them as duplicates during manual validation.

3.  Different reconstructions: This category mainly includes CT data, which was reconstructed with different reconstruction kernels. Similar to the previous category, we flagged them as duplicates during manual validation.

Examples of false negatives with hash distance larger than 100 are visualized in Fig. 6. For completeness, Fig. 7 shows the ROC curve of the manual validation (AUROC 0.917).

(a) Hash distance: 214

(b) Hash distance: 116

(c) Hash distance: 424

Figure 6: Examples of duplicates identified via manual validation with hash distances larger than 100

Figure 7: ROC curve of the manual validation (5,000 image pairs, AUROC 0.917), shown for completeness. Since the pairs were sampled separately below and above the threshold of 100, TPR and FPR are not proper estimates for the full collection, and the ROC curve is not a suitable metric for this stratified sample; PPV and NPV (Fig. 5) are better suited.

## Appendix D The effect of transformations on hash similarity

Fig. 8 shows the effect of different realistic transformations, including intensity clipping, minor cropping and unintentional left/right flips, on the perceptual hashes of cases from the AMOS, AutoPET and KiTS datasets.

Controlled evaluation. To quantify this effect beyond individual examples, we apply controlled transformations to 883 CT scans from four datasets with comparable fields of view (AMOS: 200, KiTS: 489, LiTS: 131, MSD Lung: 63) and compare the hash of each original scan with the hashes of all transformed scans. A scan and its own transformed version form a positive pair (883 pairs); a scan and the transformed version of any other scan form a negative pair (778,806 pairs). We evaluate intensity clipping to $[-1000,1000]$ HU, symmetric cropping by 2 voxels on each side along every axis, symmetric padding by 2 voxels on each side, and clipping combined with cropping. Table 2 reports TPR and FPR at the distance threshold of 100 used throughout this work, as well as the number of top-1 identification errors, i.e., scans for which the transformed version of a different scan has a smaller hash distance than their own transformed version. The hashes are largely robust to intensity clipping (TPR 0.962), whereas spatial transformations of only a few voxels strongly increase hash distances, so that fewer than 9% of the transformed scans are still detected as duplicates. The FPR remains below $10^{-5}$ for all transformations, and top-1 identification errors remain below 5%.

| Original | Intensity clipping $[-1000,1000]$ HU | Cropping by 2 voxels | Left/right flipping |
|---|---|---|---|
| AMOS |  |  |  |
| Original Image | Hash distance: 96 | Hash distance: 472 | Hash distance: 556 |
| AutoPET |  |  |  |
| Original Image | Hash distance: 113 | Hash distance: 359 | Hash distance: 28 |
| KiTS |  |  |  |
| Original Image | Hash distance: 22 | Hash distance: 144 | Hash distance: 252 |

Figure 8: Examples of image transformations and corresponding perceptual hash distances from the original image. The transformations are intensity clipping to $[-1000,1000]$ Hounsfield Units, cropping by 2 voxels along each axis, and left/right flipping.

Table 2: Controlled transformation experiment on 883 CT scans (AMOS, KiTS, LiTS, MSD Lung) at a hash distance threshold of 100. TPR: share of the 883 scans whose transformed version lies within the threshold. FPR: share of the 778,806 pairs of different scans that lie within the threshold. Top-1 errors: scans for which a different transformed scan is closer than their own transformed version.

| Transformation | TPR | FPR | Top-1 errors |
|---|---|---|---|
| Intensity clipping $[-1000,1000]$ HU | 0.962 | 0 | 3/883 |
| Cropping (2 voxels per side) | 0.087 | 0 | 8/883 |
| Padding (2 voxels per side) | 0.078 | 0 | 38/883 |
| Clipping + cropping | 0.085 | 0 | 7/883 |

## Appendix E Detailed MAP Profile

A detailed field-specific view of the MAP Profile is made available in Table 3. We also discuss several nuances of the profile in the following section.

Table 3: Metadata profile fields, descriptions, and accepted inputs.

Section Field Description Accepted input Basic information resource_type What the record describes *dataset*   *collection* title Official name of the dataset or collection Text identifier Persistent identifier (DOI, URL, or dataset ID) Text / URL / DOI version Version or release label Text license License or terms of use Controlled list (e.g., CC BY 4.0, MIT, Apache-2.0, Custom, Unknown) license_other Custom license details, if applicable Text item_count Number of items in the dataset or collection Integer $\geq 0$ item_count_unit Unit of the item count *subject*   *study*   *series*   *image* modality Imaging modality Multi-select: CT, MR, PET, PET-CT, Ultrasound, X-ray, etc. modality_other Other modality, if not listed Text body_region Body region Multi-select: Abdomen, Chest, Brain, etc. body_region_other Other body region, if not listed Text Source datasets source_name Name of the reused source dataset Text source_identifier Identifier of the source dataset Text / URL / DOI reuse_extent How much and in what form the source dataset was reused *full*   *subset*   *partial*   *unknown* relationship_to_source Conceptual relationship to the source dataset *is_subset_of*   *is_version_of*   *is_derived_from*   *is_aggregation_of*   *unknown* notes Optional explanation specific to this source dataset Text Duplicate handling duplicates_removed Whether duplicates were checked and removed *yes*   *no*   *unknown* duplicate_check_level Level at which duplicates were checked *subject*   *study*   *series*   *image* duplicate_method Method used to detect duplicates Text duplicate_method_reference Reference for the method Text / URL / citation Overlap assessment between_datasets Datasets involved in overlap assessment List of text values (min. 2) overlap_level Level at which overlap was assessed *subject*   *study*   *series*   *image* overlap_result Outcome of overlap assessment *none*   *suspected*   *confirmed*   *unknown* method Method used to assess overlap Text Processing steps step_label Short name of the processing step Text step_type Category of processing step *filtering*, *normalization*, *aggregation*, *deduplication*, *conversion*, *annotation*,   *other* description Description of what was done Text tool_used Software, script, or pipeline used Text date Date of the step Date (YYYY-MM-DD) purpose Intended purpose of the step *benchmark*   *training*   *validation*   *challenge*   *other* input_datasets Input datasets List of text values output_datasets Output datasets List of text values Contributors contributor_name Name of the contributor (person, organization, or software/pipeline) Text name_type Type of contributor *Personal*, *Organizational*, *Software* name_identifier Persistent identifier for the contributor Text / URL name_identifier_scheme Identifier scheme *ORCID*, *ROR*, *ISNI*, *GRID*, *GitHub*, *URL*, *Other* affiliation Institutional affiliation Text contributor_type DataCite-aligned contribution role *ContactPerson*, *DataCurator*, *DataManager*, *Researcher*, *ProjectLeader*, *HostingInstitution*, *Software*, *Other* contribution_description Short description of the contribution Text Additional notes additional_notes Notes about the dataset or collection Free text

### E.1 Sections of the MAP Profile

The MAP Profile is structured in sections to segregate different elements on tracing provenance and processing in a dataset. They are described as follows:

1.  Basic Information: Captures the core identity of the dataset or collection, including title, identifier, version, license, size, modality, and body region. This section provides the minimal contextual metadata needed to distinguish and reference a dataset across repositories and publications. The structure is intentionally lightweight while remaining compatible with established metadata standards and repository ecosystems.

2.  Source Datasets: Documents which datasets were reused and how they contributed to the new dataset or collection. The section distinguishes between the extent of reuse (e.g., full, subset, partial) and the semantic relationship to the source dataset (e.g., derived from, aggregation of). This supports explicit provenance tracking and helps clarify lineage in reused or republished collections.

3.  Duplicate Handling: Records whether duplicates were checked or removed, at which level (e.g., subject, series, image), and by which method. The section is intended to make duplicate management practices transparent and reproducible. It also supports interpretation of downstream analyses and benchmark results where hidden duplication may introduce bias.

4.  Overlap Assessment: Describes known or suspected overlap between datasets, supporting transparency about shared cases or images. The goal is to make potential data leakage and hidden reuse more visible in benchmarking and machine learning settings.

5.  Preprocessing Steps: Summarizes the main curation and transformation steps used to create the dataset or collection. This includes operations such as filtering, normalization, aggregation, conversion, annotation, or deduplication. Capturing preprocessing activities supports workflow traceability and provides context for how the published dataset differs from its source materials.

6.  Contributors: Identifies the people, organizations, or software pipelines involved in creating, curating, or managing the dataset. The structure is designed to align with established metadata frameworks, enabling straightforward integration and interoperability.

7.  Additional Notes: Provides space for uncertainties, caveats, or important context that does not fit elsewhere.

### E.2 What is a MAP Profile not supposed to be?

There are two important highlights of what MAP is not designed to be. First, MAP is a disclosure mechanism, not a duplicate detection method. It does not identify duplicates automatically or reconstruct missing lineage. Instead, it makes reuse, derivation, overlap risk, and deduplication decisions explicit so that they can be systematically inspected and interpreted. MAP is also not intended as a comprehensive dataset metadata standard. In contrast to descriptive frameworks such as Datasheets, [94], VIDs [96], ROADMAP [95], which aim to capture full dataset characteristics, MAP focuses narrowly on collection-specific characteristics. Therefore, it captures only the minimal information required to describe how datasets are combined, transformed, and potentially overlap, enabling analysis of dependencies across dataset collections without attempting to fully characterize the underlying data. However, as we stated earlier, they may be incorporated into existing metadata profiles.

### E.3 Why Not Have Sample level identifiers?

Reliable duplicate control could be, in principle, best achieved through stable image-level identifiers, robust to transformations (Section 3). In clinical imaging workflows, the DICOM standard provides such identifiers via the SOP Instance UID, which uniquely identifies each image and enables exact matching across datasets when preserved.

In practice, however, this ideal rarely holds for public dataset collections. Many datasets are distributed in non-DICOM formats (e.g., NIfTI or PNG), where such identifiers are absent, and identifiers are often removed or altered during de-identification or preprocessing, breaking links between images across datasets. Moreover, identifiers only support detection of exact duplicates and do not capture transformed or derived data (e.g., resampling, cropping, or relabeling), which are common in dataset reuse.

As a result, image-level identifiers, while a gold standard when available, cannot be relied upon for post hoc duplicate control in large-scale collections. We therefore recommend preserving original identifiers whenever possible and retaining them as auxiliary metadata during format conversion. At the same time, identifiers alone are insufficient and must be complemented by explicit provenance information. MAP addresses this gap by providing a structured representation of dataset-level reuse, transformation, and overlap. MAP currently records provenance at the dataset and collection level, but it can be extended to support case-level identifiers where these are available (e.g., DICOM SOP Instance UIDs), enabling applications such as the GDPR right to erasure.

### E.4 Operationalizing Provenance in Dataset Collections

To support adoption in practice, we implement MAP as part of a lightweight, web-based tool for analyzing and documenting dataset collections. The platform enables users to explore existing public datasets and collections, inspect overlap through similarity search against a reference database of perceptual hashes, and generate structured provenance metadata via a guided interface. Importantly, MAP is designed to operate both prospectively and retrospectively: it can be applied at the time of dataset release to document reuse and deduplication decisions, but also to existing datasets and collections where provenance is incomplete or missing. In the latter case, similarity-based inspection (e.g., via perceptual hashes computed locally and compared against indexed datasets) provides partial signals of overlap, which can then be formalized through the MAP profile. MAP is not intended to be fully automated: when a source dataset is created, its profile requires information that only the dataset creators can provide. When a collection is built from datasets that already have MAP profiles, however, potential overlap can be flagged directly from the profiles, since shared sources become visible before the datasets are combined. The resulting metadata can be exported in standard formats (e.g., JSON) and published alongside datasets, enabling consistent documentation across workflows. By linking dataset discovery, overlap inspection, and structured provenance reporting, the tool provides a practical pathway for making dataset reuse explicit and supporting community-driven governance of dataset collections.

## Appendix F What does Limited Provenance Mean in Table 1?

Provenance extends beyond the identification of a source dataset and instead encompasses the origin, modification, and usage of the data. We use the term limited provenance to indicate that the original publication does not provide sufficient information for detailed provenance reconstruction, such as that enabled by MAP. However, in most cases, the authors do report basic information regarding the data source, and we do not intend to suggest otherwise.

## Appendix G Datasets in our Collection

This appendix lists all 1034 datasets of the collection with their number of images. The 782 datasets from OpenNeuro are listed individually; in the dataset-level analysis (Section 3.2), they are treated as a single dataset, which gives 253 datasets.

| Name | Num. images | Link |
|---|---|---|
| A Combined Computational Modeling and Functional Imaging Study - Stage 2 (ds004529) [104] | 34 | openneuro.org |
| AbdomenAtlas 1.1 [48, 105, 27, 29] | 9262 | huggingface.co |
| AbdomenCT-1K [44, 106, 53, 107, 56, 108] | 996 | github.com |
| ACDC [109] | 300 | www.creatis.insa-lyon.fr |
| ACRIN-HNSCC-FDG-PET/CT [110, 111] | 134 | www.cancerimagingarchive.net |
| AMOS 2022 [89] | 600 | zenodo.org |
| AortaSeg24 [112, 113] | 50 | aortaseg24.grand-challenge.org |
| ATLAS (Tumour and Liver Automatic Segmentation) [114] | 60 | atlas-challenge.u-bourgogne.fr |
| ATLAS v2.0 [115, 116] | 655 | atlas.grand-challenge.org |
| ATM’22 [117, 118, 119, 120, 121, 122, 123, 124, 125] | 330 | atm22.grand-challenge.org |
| autoPET IV Longitudinal-CT [126] | 659 | fdat.uni-tuebingen.de |
| Brain MRI Dataset of Multiple Sclerosis with Consensus Manual Lesion Segmentation and Patient Meta Information [127] | 60 | doi.org |
| Brain-TR-GammaKnife [128] | 76 | www.cancerimagingarchive.net |
| BrainMetShare [129, 130] | 420 | aimi.stanford.edu |
| BraTS 2024 Africa (BraTS-SSA) [131, 132] | 380 | www.cancerimagingarchive.net |
| BraTS 2024 Brain Metastases (BraTS-MET) [131, 133] | 2872 | www.synapse.org |
| BraTS 2024 Generalizability Across Tumors (BraTS-GoAT) [131, 134, 135, 136, 137, 133, 132, 138] | 10171 | www.synapse.org |
| BraTS 2024 GLI (post-treatment glioma) [131, 139] | 5400 | arxiv.org |
| BraTS 2024 Meningioma Radiotherapy (BraTS-MEN-RT) [131, 140, 141] | 570 | doi.org |
| BraTS 2024 Pediatric (BraTS-PEDs) [131, 142] | 1317 | www.synapse.org |
| BTCV Abdomen [143] | 65 | www.synapse.org |
| BTCV Cervix [143] | 50 | www.synapse.org |
| CADS [16] | 21383 | huggingface.co |
| CHAOS [144, 145, 146] | 120 | chaos.grand-challenge.org |
| CirrMRI600+ [147, 148] | 738 | osf.io |
| COVID-19-20 [149, 150, 97] | 249 | covid-segmentation.grand-challenge.org |
| CPTAC-HNSCC [151, 152] | 245 | www.cancerimagingarchive.net |
| crossMoDA 2022 [153, 154] | 210 | zenodo.org |
| CSpineSeg [155] | 1255 | doi.org |
| CT-ICH (PhysioNet) [156, 157, 158] | 75 | physionet.org |
| CT-ORG [159] | 140 | www.cancerimagingarchive.net |
| CT-RATE [43] | 50179 | huggingface.co |
| CTPelvic1K [160, 161, 106, 53, 107, 56] | 1106 | zenodo.org |
| CTSpine1K [162, 161, 163, 150, 106, 53] | 1005 | github.com |
| CURVAS [164] | 20 | zenodo.org |
| DAP Atlas [54, 165] | 533 | github.com |
| ENHANCE.PET 1.6k [166, 167, 165] | 3194 | registry.opendata.aws |
| FDG-PET-CT-Lesions (autoPET II) [165] | 2028 | www.cancerimagingarchive.net |
| FedBCa [168] | 221 | zenodo.org |
| FLARE 2022 [169, 106, 53, 44] | 50 | flare22.grand-challenge.org |
| FLARE 2024 Task 1 (Pan-cancer CT) [170, 46, 171, 122, 165, 90, 172, 173, 106, 53, 174, 175, 176, 149, 150, 97, 177, 178, 179, 180] | 5227 | huggingface.co |
| FLARE 2024 Task 2 (LaptopSeg) [181] | 2050 | huggingface.co |
| Gold Atlas – Male Pelvis [182] | 19 | zenodo.org |
| HaN-Seg [183] | 84 | zenodo.org |
| HECKTOR 2022 [184, 185] | 1048 | hecktor.grand-challenge.org |
| HNTS-MRG 2024 [186] | 300 | zenodo.org |
| HTAN-HMS [187, 98, 188, 189, 190] | 13 | doi.org |
| HTAN-OHSU [191, 98, 188, 192, 193, 194] | 36 | doi.org |
| ImageCHD [195] | 110 | www.kaggle.com |
| INSTANCE 2022 [196, 197] | 100 | instance.grand-challenge.org |
| ISLES 2015 [198] | 112 | www.isles-challenge.org |
| ISLES 2022 [199] | 500 | zenodo.org |
| KiPA22 [200, 201, 202, 203] | 70 | kipa22.grand-challenge.org |
| KiTS23 [90] | 489 | kits-challenge.org |
| LGG MRI Segmentation (Kaggle) [204, 205, 206] | 330 | www.kaggle.com |
| LiverHccSeg [207, 208] | 17 | zenodo.org |
| LLD-MMRI [209, 210] | 3984 | github.com |
| LNDb [174, 175, 176] | 236 | zenodo.org |
| Longitudinal MR MS database (Ljubljana) [211, 212] | 662 | lit.fe.uni-lj.si |
| LungVis1.0 [213] | 22 | zenodo.org |
| M&Ms [214, 215] | 925 | www.ub.edu |
| MAMA-MIA [216, 217, 218, 219, 220, 221] | 4518 | github.com |
| Mediastinal-Lymph-Node-SEG [222] | 513 | www.cancerimagingarchive.net |
| MedSeg Liver Segments [223, 106, 53] | 50 | doi.org |
| MedSeg Musculature of the Pelvis [106, 53] | 1 | www.medseg.ai |
| MedSeg Vasculature of the Pelvis [106, 53] | 1 | www.medseg.ai |
| MedSeg Ventricles MRI Dataset [224] | 10 | doi.org |
| MRISegmentator-Abdomen [99] | 780 | github.com |
| MSD Brain Tumour [106, 53] | 3000 | medicaldecathlon.com |
| MSD Colon [106, 53] | 190 | medicaldecathlon.com |
| MSD Heart [106, 53] | 30 | medicaldecathlon.com |
| MSD Hepatic Vessel [106, 53] | 443 | medicaldecathlon.com |
| MSD Hippocampus [106, 53] | 390 | medicaldecathlon.com |
| MSD Liver [106, 53] | 200 | medicaldecathlon.com |
| MSD Lung [106, 53] | 95 | medicaldecathlon.com |
| MSD Pancreas [106, 53] | 420 | medicaldecathlon.com |
| MSD Prostate [106, 53] | 96 | medicaldecathlon.com |
| MSD Spleen [106, 53] | 61 | medicaldecathlon.com |
| MSTT-199 [225] | 199 | www.kaggle.com |
| MU-Glioma-Post [226] | 2372 | www.cancerimagingarchive.net |
| Multi-organ Abdominal CT Reference Standard Segmentations [227, 108, 57, 97, 228, 143] | 59 | zenodo.org |
| MVSeg2023 [229] | 175 | www.synapse.org |
| NCI-ISBI 2013 Challenge: Automated Segmentation of Prostate Structures [230, 231, 232] | 79 | doi.org |
| NLM-Visible-Human-Project [233] | 10 | www.nlm.nih.gov |
| OASIS-1 [100] | 436 | sites.wustl.edu |
| OpenBHB [234, 235] | 4612 | doi.org |
| OpenMind [15] | 3644 | huggingface.co |
| OpenNeuro: 100 runs at 3T (ds001553) [236] | 31 | openneuro.org |
| OpenNeuro: 28andHe (ds005115) [237] | 80 | openneuro.org |
| OpenNeuro: 28andMe (ds002674) [238] | 120 | openneuro.org |
| OpenNeuro: 3D Mapping of Neurofibrillary Tangle Burden in the Human Medial Temporal Lobe (ds003417) [239] | 36 | openneuro.org |
| OpenNeuro: 7TAMIbrain (ds003967) [240] | 60 | openneuro.org |
| OpenNeuro: [11C]DASB PET Cimbi database example (ds001420) [241] | 4 | openneuro.org |
| OpenNeuro: [11C]PS13 demonstrates pharmacologically selective and substantial binding to cyclooxygenase-1 (COX-1) in the human brain (ds004868) [242] | 11 | openneuro.org |
| OpenNeuro: [11C]SB207145 PET Cimbi database example (ds001421) [243] | 2 | openneuro.org |
| OpenNeuro: _test_julien (ds002982) [244] | 2 | openneuro.org |
| OpenNeuro: A behavioral, clinical and brain imaging dataset with focus on emotion regulation of females with fibromyalgia (ds004144) [245] | 132 | openneuro.org |
| OpenNeuro: A Chemical Signal in Human Emotional Tears Blocks Aggression in Men (ds004274) [246] | 65 | openneuro.org |
| OpenNeuro: A common neural code for representing imagined and inferred tastes (ds004312) [247] | 20 | openneuro.org |
| OpenNeuro: A comparison of denoising approaches for spoken word production related artefacts in continuous multiband fMRI data (ds004957) [248] | 18 | openneuro.org |
| OpenNeuro: A dataset recording joint EEG-fMRI during affective music listening (ds002725) [249] | 21 | openneuro.org |
| OpenNeuro: A high resolution 7-Tesla resting-state fMRI test-retest dataset with cognitive and physiological measures (ds001168) [250] | 46 | openneuro.org |
| OpenNeuro: A large-scale fMRI dataset for human action recognition (ds004488) [251] | 30 | openneuro.org |
| OpenNeuro: A large-scale fMRI dataset for the visual processing of naturalistic scenes (ds004496) [252] | 30 | openneuro.org |
| OpenNeuro: A longitudinal neuroimaging dataset on language processing in children ages 5, 7, and 9 years old (ds003604) [253] | 827 | openneuro.org |
| OpenNeuro: A mesial-to-lateral dissociation for orthographic processing in the visual cortex (ds002155) [254] | 20 | openneuro.org |
| OpenNeuro: A multi-modal human neuroimaging dataset for data integration: simultaneous EEG and fMRI acquisition during a motor imagery neurofeedback task: XP1 (ds002336) [255] | 10 | openneuro.org |
| OpenNeuro: A multi-modal human neuroimaging dataset for data integration: simultaneous EEG and fMRI acquisition during a motor imagery neurofeedback task: XP2 (ds002338) [256] | 17 | openneuro.org |
| OpenNeuro: A Multimodal Neuroimaging Dataset to Study Spatiotemporal Dynamics of Visual Processing in Humans (ds002814) [257] | 21 | openneuro.org |
| OpenNeuro: A naturalistic paradigm to investigate post-encoding neural activation patterns in relation to subsequent voluntary and intrusive recall of distressing events (ds003721) [258] | 35 | openneuro.org |
| OpenNeuro: A neural signature of contextually mediated intentional forgetting (ds001745) [259] | 24 | openneuro.org |
| OpenNeuro: A neuroimaging dataset during sequential color qualia similarity judgments (ds005126) [260] | 35 | openneuro.org |
| OpenNeuro: A PET Molecular Imaging Brain Atlas of Cyclooxygenase-1 (Kim 2021) (ds004401) [261] | 1 | openneuro.org |
| OpenNeuro: A Probability Distribution over Latent Causes, in the Orbitofrontal Cortex (ds001847) [262] | 32 | openneuro.org |
| OpenNeuro: A role for the medial temporal lobe subsystem in guiding prosociality: the effect of episodic processes on willingness to help others (ds001439) [263] | 18 | openneuro.org |
| OpenNeuro: A role for the medial temporal lobe subsystem in guiding prosociality: the effect of episodic processes on willingness to help others (Experiment 2) (ds001722) [264] | 19 | openneuro.org |
| OpenNeuro: A synchronized multimodal neuroimaging dataset to study brain language processing (ds004078) [265] | 48 | openneuro.org |
| OpenNeuro: A test-retest fMRI dataset for motor, language and spatial attention functions. (ds000114) [266] | 20 | openneuro.org |
| OpenNeuro: A Two-Week Running Intervention Reduces Symptoms Related to Depression and Increases Hippocampal Volume in Young Adults (ds003799) [267] | 144 | openneuro.org |
| OpenNeuro: ABCD protocol for BCBP (ds003098) [268] | 1 | openneuro.org |
| OpenNeuro: Abrupt hippocampal remapping signals resolution of memory interference. (ds003707) [269] | 72 | openneuro.org |
| OpenNeuro: ABSeqfMRI (ds004482) [270] | 23 | openneuro.org |
| OpenNeuro: Abstract-Category-Signal (ds004009) [271] | 33 | openneuro.org |
| OpenNeuro: Acquisition and processing methods of whole-brain layer-fMRI VASO and BOLD: The Kenshu dataset (ds003216) [272] | 22 | openneuro.org |
| OpenNeuro: action-in-auctions (ds003012) [273] | 29 | openneuro.org |
| OpenNeuro: Action-related object pairs - fMRI dataset (ds003696) [274] | 30 | openneuro.org |
| OpenNeuro: Adaptive memory distortions are predicted by feature representations in parietal cortex (ds003778) [275] | 64 | openneuro.org |
| OpenNeuro: Adjudicating between face-coding models with individual-face fMRI responses (ds000232) [276] | 40 | openneuro.org |
| OpenNeuro: Adolescent Health Risk Behavior Study (ds005012) [277] | 240 | openneuro.org |
| OpenNeuro: Adolescent language learners (ds003545) [278] | 48 | openneuro.org |
| OpenNeuro: Adult language learners (ds003542) [279] | 34 | openneuro.org |
| OpenNeuro: Aerobic Glycolysis Imaging PET-MRI (ds004054) [280] | 127 | openneuro.org |
| OpenNeuro: Affective Videos (ds000205) [281] | 11 | openneuro.org |
| OpenNeuro: Age-related differences in auditory cortex activity during spoken word recognition (ds002382) [282] | 122 | openneuro.org |
| OpenNeuro: AgeRisk (ds004711) [283] | 188 | openneuro.org |
| OpenNeuro: Aging (ds002872) [284] | 39 | openneuro.org |
| OpenNeuro: Agreeableness personality trait and social information encoding (ds003436) [285] | 55 | openneuro.org |
| OpenNeuro: AK6 (ds000241) [286] | 12 | openneuro.org |
| OpenNeuro: AMRI 16-N-0031 sleep1 (ds005127) [287] | 91 | openneuro.org |
| OpenNeuro: An fMRI dataset during a passive natural language listening task (ds003020) [288] | 32 | openneuro.org |
| OpenNeuro: An fMRI Dataset for Concept Representation with semantic feature annotations (ds004301) [289] | 11 | openneuro.org |
| OpenNeuro: An fMRI dataset for whole-body somatotopic mapping in humans (ds004044) [290] | 63 | openneuro.org |
| OpenNeuro: An fMRI dataset in response to "The Grand Budapest Hotel", a socially-rich, naturalistic movie (ds003017) [291] | 25 | openneuro.org |
| OpenNeuro: An fMRI dataset in response to large-scale short natural dynamic facial expression videos (ds005047) [292] | 5 | openneuro.org |
| OpenNeuro: An fMRI dataset of social and nonsocial reward processing in young adults (ds004920) [293] | 59 | openneuro.org |
| OpenNeuro: An fMRI Investigation of the Neurocognitive Processing of Strategies and Measures (ds004544) [294] | 38 | openneuro.org |
| OpenNeuro: An open presurgery MRI dataset of people with epilepsy and focal cortical dysplasia type II (ds004199) [295] | 340 | openneuro.org |
| OpenNeuro: An open relaxation-diffusion MRI dataset in neurosurgical studies (ds004910) [296] | 40 | openneuro.org |
| OpenNeuro: An open-access accelerated adult equivalent of the ABCD Study neuroimaging dataset (a-ABCD) (ds004097) [297] | 80 | openneuro.org |
| OpenNeuro: Analogical reasoning sequential design fMRI (ds003094) [298] | 16 | openneuro.org |
| OpenNeuro: Animated caricatures fMRI study (ds002741) [299] | 30 | openneuro.org |
| OpenNeuro: ANT: Healthy aging and Parkinson’s disease (ds001907) [300] | 18 | openneuro.org |
| OpenNeuro: Anterior cingulate engagement in a foraging context reflects choice difficulty, not foraging value (2) (ds001923) [301] | 14 | openneuro.org |
| OpenNeuro: Anterior cingulate engagement in a foraging context reflects choice difficulty, not foraging value (ds001921) [302] | 15 | openneuro.org |
| OpenNeuro: AOMIC-ID1000 (ds003097) [303] | 2768 | openneuro.org |
| OpenNeuro: AOMIC-PIOP1 (ds002785) [304] | 216 | openneuro.org |
| OpenNeuro: AOMIC-PIOP2 (ds002790) [305] | 226 | openneuro.org |
| OpenNeuro: Aphasia Recovery Cohort (ARC) Dataset (ds004884) [306] | 1122 | openneuro.org |
| OpenNeuro: ASRT (alternating serial reaction time) (ds003401) [307] | 35 | openneuro.org |
| OpenNeuro: Associative Prediction of Visual Shape in the Hippocampus (ds001517) [308] | 72 | openneuro.org |
| OpenNeuro: Attentionally modulated subjective images reconstructed from brain activity (ds003430) [309] | 82 | openneuro.org |
| OpenNeuro: Audio Cartography (ds001415) [310] | 21 | openneuro.org |
| OpenNeuro: AudioTact_YA (ds004743) [311] | 19 | openneuro.org |
| OpenNeuro: Auditory and Visual Oddball EEG-fMRI (ds000116) [312] | 34 | openneuro.org |
| OpenNeuro: Auditory Cortex Mapping Dataset (ds003082) [313] | 1 | openneuro.org |
| OpenNeuro: Auditory localization with 7T fMRI (ds001942) [314] | 143 | openneuro.org |
| OpenNeuro: AutomatedZShimSpinalCord (ds004068) [315] | 48 | openneuro.org |
| OpenNeuro: AVID: Audio-Visual Individual Differences dataset (ds004516) [316] | 43 | openneuro.org |
| OpenNeuro: AVScenes_Blind (ds002715) [317] | 8 | openneuro.org |
| OpenNeuro: Balloon Analog Risk-taking Task (ds000001) [318] | 32 | openneuro.org |
| OpenNeuro: Behavioral interventions for reducing head motion during MRI scans in children (ds000256) [319] | 40 | openneuro.org |
| OpenNeuro: Behavioral, physiological, and neural signatures of surprise during naturalistic sports viewing (ds003338) [320] | 20 | openneuro.org |
| OpenNeuro: BIDS Phenotype Aggregation Example Dataset (ds004130) [321] | 1 | openneuro.org |
| OpenNeuro: BIDS Phenotype External Example Dataset (ds004131) [322] | 1 | openneuro.org |
| OpenNeuro: BIDS Phenotype Segregation Example Dataset (ds004129) [323] | 1 | openneuro.org |
| OpenNeuro: Bids Pilot Project (ds002733) [324] | 1 | openneuro.org |
| OpenNeuro: bids_dataset (ds002606) [325] | 20 | openneuro.org |
| OpenNeuro: BIDS_PARKINSON (ds002040) [326] | 1 | openneuro.org |
| OpenNeuro: BigBrainMRICoreg (ds002016) [327] | 13 | openneuro.org |
| OpenNeuro: Bilingual speech production with functional localizers (ds004456) [328] | 128 | openneuro.org |
| OpenNeuro: Bilingualism and the brain (ds001796) [329] | 130 | openneuro.org |
| OpenNeuro: Bimodal dataset on Inner speech (ds004196) [330] | 4 | openneuro.org |
| OpenNeuro: Block design food and nonfood picture viewing task (ds000157) [331] | 30 | openneuro.org |
| OpenNeuro: Body Motor (ds003972) [332] | 8 | openneuro.org |
| OpenNeuro: BOLD Verb Generation (ds003145) [333] | 129 | openneuro.org |
| OpenNeuro: BOLD5000 (ds001499) [334] | 81 | openneuro.org |
| OpenNeuro: Braille letters - fMRI (ds004956) [335] | 15 | openneuro.org |
| OpenNeuro: Brain activity during reciprocal social interaction investigated using conversational robots as control condition (ds001740) [336] | 50 | openneuro.org |
| OpenNeuro: Brain connectivity predicts placebo response across chronic pain clinical trials (ds000208) [337] | 76 | openneuro.org |
| OpenNeuro: Brain Correlates of Deductive Reasoning in Adults (ds003076) [338] | 17 | openneuro.org |
| OpenNeuro: Brain Correlates of Math Development (ds001486) [339] | 195 | openneuro.org |
| OpenNeuro: Brain Correlates of Math Processing in Adults (ds003083) [340] | 26 | openneuro.org |
| OpenNeuro: Brain Correlates of Multisensory Lexical Processing in Adults (ds002879) [341] | 32 | openneuro.org |
| OpenNeuro: Brain correlates of speech perception in schizophrenia patients with and without auditory hallucinations (ds004302) [342] | 71 | openneuro.org |
| OpenNeuro: Brain Development of Deductive Reasoning (ds002886) [343] | 56 | openneuro.org |
| OpenNeuro: Brain Differences in Monolingual and Highly Proficient Multilingual Speakers (ds004581) [344] | 30 | openneuro.org |
| OpenNeuro: Brain Dynamics During Flow Experiences (ds003358) [345] | 35 | openneuro.org |
| OpenNeuro: Brain mechanisms disciminating enactive mental simulations of runnning and plogging (ds004946) [346] | 103 | openneuro.org |
| OpenNeuro: Brain mechanisms underlying episodic future thinking of sustainable behaviors (ds002770) [347] | 86 | openneuro.org |
| OpenNeuro: Brain Network Mechanisms of Visual Shape Completion (ds003404) [348] | 80 | openneuro.org |
| OpenNeuro: Brain surface fingerprints (ds004594) [349] | 20 | openneuro.org |
| OpenNeuro: BrainBeats (ds004213) [350] | 6 | openneuro.org |
| OpenNeuro: BrainMorphometry_DiminishedGrowth_BEANstudy_2021 (ds003877) [351] | 79 | openneuro.org |
| OpenNeuro: Brainstem fMRI signaling of surprise across different types of deviant stimuli (ds004808) [352] | 72 | openneuro.org |
| OpenNeuro: Briefly cueing memories leads to suppression of their neural representations (ds002237) [353] | 15 | openneuro.org |
| OpenNeuro: BSC_BIDS_071724 (ds005355) [354] | 12 | openneuro.org |
| OpenNeuro: BTC_postop (ds002080) [355] | 29 | openneuro.org |
| OpenNeuro: BTC_preop (ds001226) [356] | 36 | openneuro.org |
| OpenNeuro: Calorie-labeled food cues (ds001534) [357] | 42 | openneuro.org |
| OpenNeuro: Caltech Conte Center - A multimodal data resource for exploring social cognition and decision-making. (ds003798) [358] | 322 | openneuro.org |
| OpenNeuro: Caltech rsfMRI Dataset (ds002232) [359] | 6 | openneuro.org |
| OpenNeuro: Can we have a second helping? A replication study on the neurobiological mechanisms underlying self-control (ds002643) [360] | 80 | openneuro.org |
| OpenNeuro: Cast-induced plasticity (ds002766) [361] | 66 | openneuro.org |
| OpenNeuro: CAT Faces MRI experiment (ds001818) [362] | 76 | openneuro.org |
| OpenNeuro: CAT snacks functional plasticity (ds001417) [363] | 99 | openneuro.org |
| OpenNeuro: Category-biased neural representations form spontaneously during learning that emphasizes memory for specific instances (ds003851) [364] | 88 | openneuro.org |
| OpenNeuro: CCD (ds002169) [365] | 33 | openneuro.org |
| OpenNeuro: Cerebellum Retinotopic Mapping (ds002574) [366] | 4 | openneuro.org |
| OpenNeuro: Cerebrovascular Reactivity Normative Dataset (ds004604) [367] | 50 | openneuro.org |
| OpenNeuro: Cerebrovascular Reactivity: CO2 inhalation and resting state comparisons (ds005418) [368] | 35 | openneuro.org |
| OpenNeuro: CEREBRUM-7T: Fast and Fully-volumetric Brain Segmentation of 7 Tesla MR Volumes (ds003642) [369] | 9 | openneuro.org |
| OpenNeuro: CEREBRuM: a 3T MRI segmentation tool (ds002207) [370] | 7 | openneuro.org |
| OpenNeuro: changepoint fmri (ds003170) [371] | 16 | openneuro.org |
| OpenNeuro: Characterisation of laminar and vascular spatiotemporal dynamics of CBV and BOLD signals using VASO and ME-GRE at 7T in humans (ds004943) [372] | 252 | openneuro.org |
| OpenNeuro: Characterization and Treatment of Adolescent Depression (CAT-D) (ds004627) [373] | 904 | openneuro.org |
| OpenNeuro: Characterizing habit learning in the human brain at the individual and group levels: a multi-modal MRI study (ds004299) [374] | 223 | openneuro.org |
| OpenNeuro: Characterizing medial temporal lobe vulnerability to neurofibrillary tangle pathology in Alzheimer’s disease using a 3-D ex vivo MRI atlas and serial histology (ds004767) [375] | 55 | openneuro.org |
| OpenNeuro: CHN Retinotopic Mapping Dataset (ds004698) [376] | 24 | openneuro.org |
| OpenNeuro: Classification learning (ds000002) [377] | 34 | openneuro.org |
| OpenNeuro: Classification learning and reversal (ds000052) [378] | 38 | openneuro.org |
| OpenNeuro: Classification learning and tone-counting (ds000011) [379] | 28 | openneuro.org |
| OpenNeuro: CMRR Workshop (ds001563) [380] | 27 | openneuro.org |
| OpenNeuro: Cognitive control of sensory pain encoding in the pregenual anterior cingulate cortex. d1 - decoder construction in day 1, d2 - adaptive control in day 2. (ds002596) [381] | 19 | openneuro.org |
| OpenNeuro: Cognitive Control Theoretic Mechanisms of Real-time fMRI-Guided Neuromodulation (CTM) (ds003831) [382] | 73 | openneuro.org |
| OpenNeuro: Cognitive tasks, anatomical MRI, and functional MRI data evaluating the construct of self-regulation (ds004636) [383] | 321 | openneuro.org |
| OpenNeuro: Cognitive Training (ds002843) [384] | 583 | openneuro.org |
| OpenNeuro: Collaborations and deceptions in strategic interactions revealed by hyperscanning fMRI (ds004103) [385] | 66 | openneuro.org |
| OpenNeuro: columnar Finger representations (ds002358) [386] | 48 | openneuro.org |
| OpenNeuro: CommCon (ds004663) [387] | 68 | openneuro.org |
| OpenNeuro: Comparing language lateralisation using fMRI and fTCD (ds004073) [388] | 51 | openneuro.org |
| OpenNeuro: Competition between items in working memory leads to forgetting (ds001232) [389] | 21 | openneuro.org |
| OpenNeuro: Component processes of word reading in adults and children (ds003459) [390] | 63 | openneuro.org |
| OpenNeuro: Concrete Permuted Rule Operations (ds003701) [391] | 192 | openneuro.org |
| OpenNeuro: Concurrent response and action effect representations across the somatomotor cortices during novel task preparation. (ds004829) [392] | 30 | openneuro.org |
| OpenNeuro: Conditional Visual Associative Learning Task (ds002149) [393] | 20 | openneuro.org |
| OpenNeuro: Confidence in Detection and Discrimination (ds003669) [394] | 46 | openneuro.org |
| OpenNeuro: Confidence in Equal and Unequal Variance Settings (ds004081) [395] | 35 | openneuro.org |
| OpenNeuro: Consensus-seeking and conflict-resolving: an fMRI study on college couples’ shopping interaction (ds003103) [396] | 30 | openneuro.org |
| OpenNeuro: Context-dependent cognitive control | Flanker task (ds001751) [397] | 20 | openneuro.org |
| OpenNeuro: Contrast Response Functions (ds002522) [398] | 95 | openneuro.org |
| OpenNeuro: Correcting False Memories: The Effect of Mnemonic Generalization on Original Memory Traces (ds002242) [399] | 70 | openneuro.org |
| OpenNeuro: Cortical myelin measured by the T1w/T2w ratio in individuals with depressive disorders and healthy controls (ds003653) [400] | 176 | openneuro.org |
| OpenNeuro: Cost Analysis TBI (ds000220) [401] | 66 | openneuro.org |
| OpenNeuro: Creative desicion making in soccer (ds002878) [402] | 35 | openneuro.org |
| OpenNeuro: Cross-language repetition priming (ds000051) [403] | 41 | openneuro.org |
| OpenNeuro: Cross-Sectional Multidomain Lexical Processing (ds002236) [404] | 91 | openneuro.org |
| OpenNeuro: Cross-stage neural pattern similarity in the hippocampus predicts false memory derived from post-event inaccurate information (ds004261) [405] | 56 | openneuro.org |
| OpenNeuro: CS-DSI (ds004737) [406] | 20 | openneuro.org |
| OpenNeuro: Data from: Comprehensive ultrahigh resolution whole brain in vivo MRI dataset as a human phantom (ds003563) [407] | 198 | openneuro.org |
| OpenNeuro: Dataset Clinical Epilepsy iEEG to BIDS - RESPect_longterm_iEEG (ds003848) [408] | 6 | openneuro.org |
| OpenNeuro: Dataset of intracranial EEG during cortical stimulation evoking visual effects (ds005169) [409] | 20 | openneuro.org |
| OpenNeuro: Dataset2 (ds005056) [410] | 25 | openneuro.org |
| OpenNeuro: dataset_for_test (ds004339) [411] | 2 | openneuro.org |
| OpenNeuro: Datasets with and without deliberate head movements for evaluating the performance of markerless prospective motion correction and selective reacquisition in a general clinical protocol for brain MRI (ds004332) [412] | 620 | openneuro.org |
| OpenNeuro: Decoding intentions of self and others (ds001228) [413] | 23 | openneuro.org |
| OpenNeuro: Decoding of multisensory semantics and memories in low-level visual cortex (ds001345) [414] | 12 | openneuro.org |
| OpenNeuro: Deep Image Reconstruction (ds001506) [415] | 77 | openneuro.org |
| OpenNeuro: Delay Discounting Bidding (ds002989) [416] | 40 | openneuro.org |
| OpenNeuro: Demo (ds004564) [417] | 2 | openneuro.org |
| OpenNeuro: Denoising task-correlated head motion from motor-task fMRI data with multi-echo ICA (ds004662) [418] | 8 | openneuro.org |
| OpenNeuro: Dense Investigation of Variability of Affect (DIVA) (ds002278) [419] | 540 | openneuro.org |
| OpenNeuro: Depression Treatment by Medial Prefrontal Real-Time fMRI Neurofeedback (ds003770) [420] | 8 | openneuro.org |
| OpenNeuro: Descriptive name for this dataset (ds004720) [421] | 4 | openneuro.org |
| OpenNeuro: Development of Symbolic Number Processing (ds002116) [422] | 57 | openneuro.org |
| OpenNeuro: Developmental change in prefrontal cortex recruitment supports the emergence of value-guided memory (ds003499) [423] | 367 | openneuro.org |
| OpenNeuro: Developmental changes in brain function underlying the influence of reward processing on inhibitory control (Slot Reward) (ds000120) [424] | 26 | openneuro.org |
| OpenNeuro: Developmental Relaxometry 2023 (ds004611) [425] | 356 | openneuro.org |
| OpenNeuro: Dichoptic Magno/Parvo (ds003043) [426] | 3 | openneuro.org |
| OpenNeuro: Differences in Chemo-signaling Compound-Evoked Brain Activity in Male and Female Young Adults: A Pilot Study in the Role of Sexual Dimorphism in Olfactory Chemo-Signaling (ds003606) [427] | 29 | openneuro.org |
| OpenNeuro: Differential brain mechanisms of selection and maintenance of information during working memory (MEG data) (ds002550) [428] | 22 | openneuro.org |
| OpenNeuro: Differential contributions of ventral striatum subregions in the motivational and hedonic components of the affective response to reward (ds003487) [429] | 24 | openneuro.org |
| OpenNeuro: Differential cortical and subcortical visual processing with eyes shut (ds005194) [430] | 8 | openneuro.org |
| OpenNeuro: Differentiation of functional networks during long-term memory retrieval in children and adolescents (ds001748) [431] | 62 | openneuro.org |
| OpenNeuro: Disentangling the origins of confidence in speeded perceptual judgments through multimodal imaging (ds002158) [432] | 19 | openneuro.org |
| OpenNeuro: Dissociable neural mechanisms track evidence accumulation for selection of attention versus action (ds001715) [433] | 34 | openneuro.org |
| OpenNeuro: Distinct brain systems mediate the effects of nociceptive input and self-regulation on pain (ds000140) [434] | 33 | openneuro.org |
| OpenNeuro: DMCC13benchmark (ds003452) [435] | 26 | openneuro.org |
| OpenNeuro: DMCC55B (ds003465) [436] | 110 | openneuro.org |
| OpenNeuro: Dorsal anterior cingulate and ventromedial prefrontal cortex have inverse roles in both foraging and economic choice (ds001762) [437] | 31 | openneuro.org |
| OpenNeuro: ds000006 (ds000006) [438] | 56 | openneuro.org |
| OpenNeuro: ds000017 (ds000017) [439] | 48 | openneuro.org |
| OpenNeuro: ds000245_R1.0.0 (ds000245) [440] | 45 | openneuro.org |
| OpenNeuro: ds004590 (ds004590) [441] | 19 | openneuro.org |
| OpenNeuro: ds005063 (ds005063) [442] | 2 | openneuro.org |
| OpenNeuro: dStreamUpgrade (ds003495) [443] | 48 | openneuro.org |
| OpenNeuro: DTI data from ’Fiber architecture in the ventromedial striatum and its relation with the bed nucleus of the stria terminalis’ (ds003047) [444] | 11 | openneuro.org |
| OpenNeuro: DWI Traveling Human Phantom Study (ds000206) [445] | 118 | openneuro.org |
| OpenNeuro: Dynamic changes in neural representations underlie the repetition effect on false memory (ds003789) [446] | 32 | openneuro.org |
| OpenNeuro: Dynamic representation of the subjective value of information (ds003758) [447] | 15 | openneuro.org |
| OpenNeuro: Dynamic_Passive_Threat (ds002320) [448] | 161 | openneuro.org |
| OpenNeuro: Early stressful experiences are associated with reduced neural responses to naturalistic emotional and social content in children (ds004228) [449] | 70 | openneuro.org |
| OpenNeuro: EDDEN: Evaluation of Diffusion MRI DENoising (ds004666) [450] | 3 | openneuro.org |
| OpenNeuro: Effects of a seven-week running intervention with moderate intensity on the volume of the hippocampus and depressive symptoms in young men from the general population. (ds004937) [451] | 87 | openneuro.org |
| OpenNeuro: Effects of ON/OFF deep brain stimulation on cognitive control in treatment-resistant depression (EEG) (ds001784) [452] | 10 | openneuro.org |
| OpenNeuro: Effects of Phase Regression on High-Resolution Functional MRI of the Primary Visual Cortex (ds003427) [453] | 52 | openneuro.org |
| OpenNeuro: Effects of propofol anesthesia on rates of cerebral protein synthesis (ds004730) [454] | 10 | openneuro.org |
| OpenNeuro: Effects of temporal community structure learning on reasoning decisions (ds004094) [455] | 111 | openneuro.org |
| OpenNeuro: eLife39497 (ds002797) [456] | 22 | openneuro.org |
| OpenNeuro: Emo-FilM (ds004892) [457] | 30 | openneuro.org |
| OpenNeuro: Emotion and Development Branch Phenotyping and DTI (2012-2017) (ds004605) [458] | 265 | openneuro.org |
| OpenNeuro: Emotion Category and Face Perception Task Optimized for Multivariate Pattern Analysis (ds003548) [459] | 32 | openneuro.org |
| OpenNeuro: Emotion regulation in the Ageing Brain, University of Reading, BBSRC (ds002366) [460] | 34 | openneuro.org |
| OpenNeuro: Emotion regulation in the Ageing Brain, University of Reading, BBSRC (ds002620) [461] | 81 | openneuro.org |
| OpenNeuro: Emotional learning retroactively promotes memory integration through rapid neural reactivation and reorganization (ds004109) [462] | 31 | openneuro.org |
| OpenNeuro: EMOTIVE IDIOMS (ds002727) [463] | 23 | openneuro.org |
| OpenNeuro: EmpaToM with PPI-R, TAS, and EQ (ds003354) [464] | 10 | openneuro.org |
| OpenNeuro: Estimation of in-scanner head pose changes during structural MRI using a convolutional neural network trained on eye tracker video (ds003381) [465] | 81 | openneuro.org |
| OpenNeuro: EUPD Cyberball (ds000214) [466] | 36 | openneuro.org |
| OpenNeuro: EuskalIBUR (ds003192) [467] | 28 | openneuro.org |
| OpenNeuro: Evaluating methods for measuring background connectivity in slow event-related fMRI designs (ds004349) [468] | 114 | openneuro.org |
| OpenNeuro: Event-related VASO (ds004539) [469] | 6 | openneuro.org |
| OpenNeuro: Evidence Accumulation in Value-Based decisions (ds002734) [470] | 22 | openneuro.org |
| OpenNeuro: Evidence supporting a time-limited hippocampal role in retrieving autobiographical memories (ds003511) [471] | 40 | openneuro.org |
| OpenNeuro: Ex vivo MRI atlas of the human medial temporal lobe: characterizing neurodegeneration due to tau pathology (ds003052) [472] | 50 | openneuro.org |
| OpenNeuro: Examining effects of arousal on responses to salient and non-salient stimuli in younger and older adults (ds001242) [473] | 128 | openneuro.org |
| OpenNeuro: Example Fieldmaps (ds001600) [474] | 1 | openneuro.org |
| OpenNeuro: Example MR artifacts (ds001178) [475] | 16 | openneuro.org |
| OpenNeuro: Experience Sampling in Resting State (ds004134) [476] | 36 | openneuro.org |
| OpenNeuro: Exploring the Neural Correlates of Feedback-Related Reward Saliency and Valence During Real-Time fMRI-Based Neurofeedback (ds004142) [477] | 10 | openneuro.org |
| OpenNeuro: Exploring the Resting State Neural Activity of Monolinguals and Late and Early Bilinguals (ds001747) [478] | 92 | openneuro.org |
| OpenNeuro: Face processing EEG dataset for EEGLAB (ds002718) [479] | 18 | openneuro.org |
| OpenNeuro: Fast Event-Related Mapping of Population Fingertip Tuning Properties in Human Sensorimotor Cortex at 7T (ds003990) [480] | 28 | openneuro.org |
| OpenNeuro: fc-reliability-spinalcord (ds004386) [481] | 48 | openneuro.org |
| OpenNeuro: Fear in the mind’s eye: the neural correlates of differential fear acquisision to imagined conditioned stimuli (ds004393) [482] | 30 | openneuro.org |
| OpenNeuro: Feature Discrimination (ds001590) [483] | 32 | openneuro.org |
| OpenNeuro: FeedBES - FeedBack signals from Episodic and Semantic memories. (ds003691) [484] | 87 | openneuro.org |
| OpenNeuro: Female action video game players. (ds000253) [485] | 20 | openneuro.org |
| OpenNeuro: FilmFestival (ds004042) [486] | 20 | openneuro.org |
| OpenNeuro: Finger sequence planning (ds003684) [487] | 115 | openneuro.org |
| OpenNeuro: First-in-human evaluation of [11C]PS13, a novel PET radioligand, to quantify cyclooxygenase-1 in the brain (ds004230) [488] | 16 | openneuro.org |
| OpenNeuro: Fixating Targets in Visual Search: The Role of Dorsal and Ventral Attention Networks in the Processing of Relevance and Rarity (ds005267) [489] | 21 | openneuro.org |
| OpenNeuro: Flanker task (event-related) (ds000102) [490] | 26 | openneuro.org |
| OpenNeuro: Flavour Pleasantness (Oral Nutritional Supplements) (ds000218) [491] | 19 | openneuro.org |
| OpenNeuro: Flavour Pleasantness (Regular Products) (ds000219) [492] | 21 | openneuro.org |
| OpenNeuro: FLUX: A pipeline for MEG analysis (ds004346) [493] | 1 | openneuro.org |
| OpenNeuro: fMRI data for: Multimodal single-neuron, intracranial EEG, and fMRI brain responses during movie watching in human patients (ds004798) [494] | 46 | openneuro.org |
| OpenNeuro: fMRI dataset on program comprehension and expertise (ds002411) [495] | 29 | openneuro.org |
| OpenNeuro: fMRI dataset: Violations of psychological and physical expectations in human adult brains (ds004934) [496] | 44 | openneuro.org |
| OpenNeuro: fMRI: Audiovisual Valence Congruence (ds003507) [497] | 21 | openneuro.org |
| OpenNeuro: fMRI: resting state and arithmetic task (ds002422) [498] | 46 | openneuro.org |
| OpenNeuro: Food and Brain Study (ds004697) [499] | 84 | openneuro.org |
| OpenNeuro: Foraging in competitive and hazardous environments (ds003484) [500] | 20 | openneuro.org |
| OpenNeuro: Forrest Gump (ds000113) [501] | 100 | openneuro.org |
| OpenNeuro: ForrestGump-MEG (ds003633) [502] | 11 | openneuro.org |
| OpenNeuro: fribblesFMRI_object-value-construction (ds002994) [503] | 56 | openneuro.org |
| OpenNeuro: FridayNightLights_Study1 (ds003524) [504] | 13 | openneuro.org |
| OpenNeuro: FridayNightLights_Study2 (ds003521) [505] | 35 | openneuro.org |
| OpenNeuro: FSL open science dev dataset (ds002293) [506] | 1 | openneuro.org |
| OpenNeuro: FSL open science dev dataset (ds002328) [507] | 2 | openneuro.org |
| OpenNeuro: Functional Connectivity of Music-Induced Analgesia in Fibromyalgia (ds001928) [508] | 40 | openneuro.org |
| OpenNeuro: Functional magnetic resonance imaging data for the neural dynamics underlying the acquisition of distinct auditory categories (ds003764) [509] | 60 | openneuro.org |
| OpenNeuro: Functional MRI dataset for evaluating brain synchrony among dance spectators (ds004783) [510] | 26 | openneuro.org |
| OpenNeuro: Functionally dissociable influences on learning rate in a dynamic environment (ds003772) [511] | 32 | openneuro.org |
| OpenNeuro: Game of Thrones - A naturalistic viewing dataset (ds004848) [512] | 73 | openneuro.org |
| OpenNeuro: GAZE PRF (ds004091) [513] | 40 | openneuro.org |
| OpenNeuro: gaze_exp (ds004271) [514] | 10 | openneuro.org |
| OpenNeuro: Generic Object Decoding (fMRI on ImageNet) (ds001246) [515] | 62 | openneuro.org |
| OpenNeuro: Gloups (ds004597) [516] | 54 | openneuro.org |
| OpenNeuro: Goal-directed motor task (ds004056) [517] | 145 | openneuro.org |
| OpenNeuro: Grant DataSet (ds005412) [518] | 1 | openneuro.org |
| OpenNeuro: Hand-selective visual regions represent how to grasp 3D tools for use: brain decoding during real actions (ds003342) [519] | 38 | openneuro.org |
| OpenNeuro: Handedness and Symbolic Number Representation (ds001838) [520] | 53 | openneuro.org |
| OpenNeuro: Haptic three-dimensional curved surface exploration fMRI dataset (ds003466) [521] | 60 | openneuro.org |
| OpenNeuro: Head-to-Ball Impacts in Collegiate Soccer Players (ds002940) [522] | 48 | openneuro.org |
| OpenNeuro: Headmold (ds002735) [523] | 20 | openneuro.org |
| OpenNeuro: Hearing loss Connectome (ds005026) [524] | 82 | openneuro.org |
| OpenNeuro: Heart rate and insula activity increase in response to music in individuals with high interoceptive sensitivity (ds004894) [525] | 49 | openneuro.org |
| OpenNeuro: Heart rate variability biofeedback training and emotion regulation (ds003823) [526] | 656 | openneuro.org |
| OpenNeuro: High-field 7T Visual fMRI Datasets (ds002702) [527] | 112 | openneuro.org |
| OpenNeuro: High-order areas and auditory cortex both represent the high-level event structure of music (ds004007) [528] | 25 | openneuro.org |
| OpenNeuro: High-res gradient echo EPI and 3D GRASE data of auditory cortex (ds004814) [529] | 27 | openneuro.org |
| OpenNeuro: High-resolution CBV and BOLD in the human somatosensory cortex during finger stimulation at 7T (ds005238) [530] | 72 | openneuro.org |
| OpenNeuro: Highresolution developement (ds004458) [531] | 1 | openneuro.org |
| OpenNeuro: Hippocampal Systems for Event Encoding and Sequencing during Ongoing Narrative Comprehension (ds005215) [532] | 65 | openneuro.org |
| OpenNeuro: Hippocampal-neocortical interactions sharpen over time for predictive actions (ds001946) [533] | 72 | openneuro.org |
| OpenNeuro: Hormone Health Study (HHS) (ds005360) [534] | 66 | openneuro.org |
| OpenNeuro: How ovarian hormones influence the behaviroal activation and inhibition system through the dopamine pathway (ds003114) [535] | 49 | openneuro.org |
| OpenNeuro: Human es-fMRI Resource: Concurrent deep-brain stimulation and whole-brain functional MRI (ds002799) [536] | 69 | openneuro.org |
| OpenNeuro: Human hippocampal replay during rest prioritizes weakly learned information and predicts memory performance (ds001454) [537] | 97 | openneuro.org |
| OpenNeuro: Human Olfaction Without Apparent Olfactory Bulbs (ds002185) [538] | 47 | openneuro.org |
| OpenNeuro: Human-Object Interaction (ds001235) [539] | 12 | openneuro.org |
| OpenNeuro: hyper (ds004280) [540] | 2 | openneuro.org |
| OpenNeuro: IBC (ds002685) [541] | 62 | openneuro.org |
| OpenNeuro: Identification of an Amygdala-Thalamic Circuit That Acts as a Central Gain Mechanism in Taste Perception (ds003424) [542] | 28 | openneuro.org |
| OpenNeuro: Identifying and characterizing scene representations relevant for categorization behavior (ds004693) [543] | 29 | openneuro.org |
| OpenNeuro: Identifying cortical areas that underlie the transformation from 2D retinal to 3D head-centric motion signals (ds004443) [544] | 18 | openneuro.org |
| OpenNeuro: Image segmentation Based on Relative Motion and Relative Disparity Cues (central letter task) (ds001978) [545] | 8 | openneuro.org |
| OpenNeuro: Image segmentation Based on Relative Motion and Relative Disparity Cues (passive fixation) (ds001984) [546] | 14 | openneuro.org |
| OpenNeuro: Imaging [18F]AV-1451 and [18F]AV-45 in acute and chronic traumatic brain injury (ds000204) [547] | 2 | openneuro.org |
| OpenNeuro: Immaturities in Reward Processing and Its Influence on Inhibitory Control in Adolescence (Ring Reward) (ds000121) [548] | 28 | openneuro.org |
| OpenNeuro: In-scanner head motion and structural covariance networks (ds003639) [549] | 58 | openneuro.org |
| OpenNeuro: Incidental encoding task (Posner Cueing Paradigm) (ds000110) [550] | 36 | openneuro.org |
| OpenNeuro: Increased brain reactivity to gambling unavailability is a marker of problem gambling (ds002513) [551] | 65 | openneuro.org |
| OpenNeuro: Increasing stimulus similarity drives nonmonotonic representational change in hippocampus (ds004006) [552] | 82 | openneuro.org |
| OpenNeuro: Indiv Diffs ReadingSkill (ds001365) [553] | 35 | openneuro.org |
| OpenNeuro: Individual Brain Charting (ds000244) [554] | 38 | openneuro.org |
| OpenNeuro: Individual Differences in Fluid Reasoning and RAPM-like Problem Solving (ds003454) [555] | 23 | openneuro.org |
| OpenNeuro: Individual differences in frontoparietal plasticity in humans (ds003849) [556] | 184 | openneuro.org |
| OpenNeuro: Individual risk attitudes arise from noise in neurocognitive magnitude representations. (ds004259) [557] | 64 | openneuro.org |
| OpenNeuro: Infant FreeSurfer test subject (CNYBCH) (ds004776) [558] | 1 | openneuro.org |
| OpenNeuro: Information Filtering in Electronic Networks of Practice: An fMRI Investigation of Expectation [Dis]confirmation (ds001353) [559] | 57 | openneuro.org |
| OpenNeuro: Informative neural representations of unseen contents during higher-order processing in human brains and deep artificial networks (ds003927) [560] | 7 | openneuro.org |
| OpenNeuro: Integration of sweet taste and metabolism determines carbohydrate reward - study 1 (ds000229) [561] | 15 | openneuro.org |
| OpenNeuro: Integration of sweet taste and metabolism determines carbohydrate reward-study 3 (ds000231) [562] | 9 | openneuro.org |
| OpenNeuro: Inter-individual deep image reconstruction (ds003993) [563] | 11 | openneuro.org |
| OpenNeuro: Interacting representations of mental states and traits (ds004217) [564] | 67 | openneuro.org |
| OpenNeuro: Interoception during aging: The heartbeat detection task (ds003763) [565] | 62 | openneuro.org |
| OpenNeuro: InterTVA. A multimodal MRI dataset for the study of inter-individual differences in voice perception and identification. (ds001771) [566] | 80 | openneuro.org |
| OpenNeuro: Intracranial recordings using BCI2000 and the CorTec BrainInterchange (ds004624) [567] | 2 | openneuro.org |
| OpenNeuro: Intuitive physics with fMRI (ds002841) [568] | 29 | openneuro.org |
| OpenNeuro: Inverse Base Rate (ds001302) [569] | 23 | openneuro.org |
| OpenNeuro: Investigating the visual number form area: A replication study (ds002033) [570] | 43 | openneuro.org |
| OpenNeuro: Ironia VEV (ds001652) [571] | 15 | openneuro.org |
| OpenNeuro: Ironia VEV (ds004533) [572] | 88 | openneuro.org |
| OpenNeuro: Isometric exercise facilitates attention to salient events in women via the noradrenergic system (ds002647) [573] | 182 | openneuro.org |
| OpenNeuro: Kung Fu Panda (ds002684) [574] | 14 | openneuro.org |
| OpenNeuro: Kwok et al., 2023, Human Brain Mapping (ds004791) [575] | 68 | openneuro.org |
| OpenNeuro: L2_SENTENCES (ds002842) [576] | 22 | openneuro.org |
| OpenNeuro: language fMRI (ds004765) [577] | 136 | openneuro.org |
| OpenNeuro: Language Learning Aptitude dataset (ds003508) [578] | 114 | openneuro.org |
| OpenNeuro: Language Production fMRI (ds002014) [579] | 1 | openneuro.org |
| OpenNeuro: Large Single-Subject Functional MRI Datasets at 7T (ds001555) [580] | 55 | openneuro.org |
| OpenNeuro: Large-scale fMRI dataset for the design of motor-based Brain-Computer Interfaces (ds005366) [581] | 153 | openneuro.org |
| OpenNeuro: Lausanne_TOF-MRA_Aneurysm_Cohort (ds003949) [582] | 591 | openneuro.org |
| OpenNeuro: Layer VASO in visual system (ds001547) [583] | 20 | openneuro.org |
| OpenNeuro: Layer-dependent activity in human prefrontal cortex during working memory (ds002076) [584] | 13 | openneuro.org |
| OpenNeuro: Le Petit Prince Hong Kong: Naturalistic fMRI and EEG dataset from older Cantonese speakers (ds004718) [585] | 50 | openneuro.org |
| OpenNeuro: Le Petit Prince: A multilingual fMRI corpus using ecological stimuli (ds003643) [586] | 112 | openneuro.org |
| OpenNeuro: Learning and memory: motor skill consolidation and intermanual transfer (ds000170) [587] | 15 | openneuro.org |
| OpenNeuro: Learning Naturalistic Temporal Structure in the Posterior Medial Network (ds001545) [588] | 30 | openneuro.org |
| OpenNeuro: Learning rules of engagement for social exchange within and between groups (ds004553) [589] | 50 | openneuro.org |
| OpenNeuro: Learning the statistics of pain (ds003836) [590] | 70 | openneuro.org |
| OpenNeuro: Learning, Inhibitory Control, and Perception (ds002543) [591] | 49 | openneuro.org |
| OpenNeuro: Left Out: The Effect of Handedness on fMRI Activation in Memory Paradigms (ds004589) [592] | 197 | openneuro.org |
| OpenNeuro: LFContrast (ds003752) [593] | 6 | openneuro.org |
| OpenNeuro: LGN Layers Data (ds004187) [594] | 171 | openneuro.org |
| OpenNeuro: Lingering representations of stimuli influence recall organization (ds001521) [595] | 41 | openneuro.org |
| OpenNeuro: Listening task (ds004285) [596] | 156 | openneuro.org |
| OpenNeuro: Litebook_Alertness_Study (ds004219) [597] | 20 | openneuro.org |
| OpenNeuro: Loci case study (ds001379) [598] | 1 | openneuro.org |
| OpenNeuro: Locus coeruleus activity strengthens prioritized memories under arousal (ds002011) [599] | 62 | openneuro.org |
| OpenNeuro: London Heath Sciences Center Parkinson’s Disease Dataset (LHSCPD) (ds004471) [600] | 40 | openneuro.org |
| OpenNeuro: Long-term Memory (LTM) for famous Faces, Places, and common Objects (ds001497) [601] | 10 | openneuro.org |
| OpenNeuro: Longitudinal Brain Correlates of Multisensory Lexical Processing in Children (ds001894) [602] | 237 | openneuro.org |
| OpenNeuro: Loss and enhancement of layer-selective signals in geniculostriate and corticotectal pathways of adult human amblyopia (ds003892) [603] | 48 | openneuro.org |
| OpenNeuro: Luminance (ds004065) [604] | 20 | openneuro.org |
| OpenNeuro: Maclaren test-retest brain volume dataset (ds000239) [605] | 120 | openneuro.org |
| OpenNeuro: Magic, Memory, and Curiosity (MMC) fMRI Dataset (ds004182) [606] | 50 | openneuro.org |
| OpenNeuro: magic_carpet (ds004455) [607] | 94 | openneuro.org |
| OpenNeuro: Magnetoencephalographic (MEG) Pitch and Duration Mismatch Negativity (MMN) in First-Episode Psychosis (ds004837) [608] | 60 | openneuro.org |
| OpenNeuro: Magnitude Effect (ds000223) [609] | 19 | openneuro.org |
| OpenNeuro: Mapping the Connectome of Synaesthesia: An Open Access MRI Dataset (ds004466) [610] | 254 | openneuro.org |
| OpenNeuro: MASiVar: Multisite, Multiscanner, and Multisubject Acquisitions for Studying Variability in Diffusion Weighted Magnetic Resonance Imaging (ds003416) [611] | 166 | openneuro.org |
| OpenNeuro: Maternal Brain Project (ds005299) [612] | 54 | openneuro.org |
| OpenNeuro: Maturational Changes in Anterior Cingulate and Frontoparietal Recruitment Support the Development of Error Processing and Inhibitory Control (Antistate) (ds000119) [613] | 73 | openneuro.org |
| OpenNeuro: MB-EPI-comparison (ds002603) [614] | 68 | openneuro.org |
| OpenNeuro: MBSR (ds005016) [615] | 347 | openneuro.org |
| OpenNeuro: Meditacion Interocepcion (ds002614) [616] | 1 | openneuro.org |
| OpenNeuro: MEG-BIDS Brainstorm data sample (ds000246) [617] | 1 | openneuro.org |
| OpenNeuro: MEG-BIDS OMEGA RestingState_sample (ds000247) [618] | 5 | openneuro.org |
| OpenNeuro: Memory and decision making dataset (ds002006) [619] | 30 | openneuro.org |
| OpenNeuro: Mental imagery can generate and regulate acquired differential fear conditioned reactivity (ds003425) [620] | 25 | openneuro.org |
| OpenNeuro: Mesolimbic dopamine D2 receptors and neural representations of subjective value (ds002041) [621] | 25 | openneuro.org |
| OpenNeuro: Michigan Longitudinal Study (ds005027) [622] | 350 | openneuro.org |
| OpenNeuro: Milky-Vodka (ds001131) [623] | 54 | openneuro.org |
| OpenNeuro: Mind Captioning (ds005191) [624] | 109 | openneuro.org |
| OpenNeuro: MIND DATA (ds004107) [625] | 8 | openneuro.org |
| OpenNeuro: Mixed-gambles task (ds000005) [626] | 32 | openneuro.org |
| OpenNeuro: MNE-somato-data-bids (anonymized) (ds003104) [627] | 1 | openneuro.org |
| OpenNeuro: Mobile EEG split-belt walking study (ds004475) [628] | 30 | openneuro.org |
| OpenNeuro: Modafinil alters intrinsic functional connectivity of the right posterior insula: a pharmacological resting state fMRI study (ds000133) [629] | 51 | openneuro.org |
| OpenNeuro: Modality-based Multitasking and Practice - fMRI (ds005038) [630] | 59 | openneuro.org |
| OpenNeuro: Model-based fMRI reveals co-existing specific and generalized concept representations (ds002813) [631] | 75 | openneuro.org |
| OpenNeuro: Modeling an auditory stimulated brain under altered states of consciousness using the generalized ising model (ds003171) [632] | 17 | openneuro.org |
| OpenNeuro: Modeling Face Recognition in the Predictive Coding Framework: OpenNeuro: Modeling short visual events through the BOLD Moments video fMRI dataset and metadata. (ds005165) [633] | 20 | openneuro.org |
| OpenNeuro: Monash DaCRA fPET-fMRI (ds003397) [634] | 103 | openneuro.org |
| OpenNeuro: Monash rsPET-MR (ds002898) [635] | 27 | openneuro.org |
| OpenNeuro: Monash vis-fPET-fMRI (ds003382) [636] | 170 | openneuro.org |
| OpenNeuro: Monetary Incentive Delay task (ds003858) [637] | 12 | openneuro.org |
| OpenNeuro: Mood induction in MDD and healthy adolescents (ds003568) [638] | 49 | openneuro.org |
| OpenNeuro: Moral judgments of intentional and accidental moral violations across Harm and Purity domains (ds000212) [639] | 39 | openneuro.org |
| OpenNeuro: MorphoSem (ds004786) [640] | 40 | openneuro.org |
| OpenNeuro: Motor sequence learning (ds002776) [641] | 26 | openneuro.org |
| OpenNeuro: motor-fmri (ds005239) [642] | 4 | openneuro.org |
| OpenNeuro: Mouse_opto_DRN (ds001541) [643] | 51 | openneuro.org |
| OpenNeuro: Mouse_rest_3xTG (ds001890) [644] | 53 | openneuro.org |
| OpenNeuro: Mouse_rest_KCLtraining (ds001591) [645] | 2 | openneuro.org |
| OpenNeuro: Mouse_rest_psilocybin (ds001725) [646] | 1 | openneuro.org |
| OpenNeuro: MouseLemurAtlas_MRIraw (ds001945) [647] | 34 | openneuro.org |
| OpenNeuro: Movement-related artefacts (MR-ART) dataset (ds004173) [648] | 436 | openneuro.org |
| OpenNeuro: MPI-Leipzig_Mind-Brain-Body (ds000221) [649] | 2029 | openneuro.org |
| OpenNeuro: MRI data from 20 adults in response to videos of dialogue and monologue from Sesame Street (ds004467) [650] | 18 | openneuro.org |
| OpenNeuro: MRI data of 3-12 year old children and adults during viewing of a short animated film (ds000228) [651] | 155 | openneuro.org |
| OpenNeuro: MRI data of 40 adult participants in response to a cue induced craving task following food fasting, social isolation and baseline (within-subject design) (ds003242) [652] | 192 | openneuro.org |
| OpenNeuro: mriquality (ds002848) [653] | 5 | openneuro.org |
| OpenNeuro: Multi-Domain Task Battery (MDTB) (ds002105) [654] | 174 | openneuro.org |
| OpenNeuro: Multi-echo Cambridge (ds000258) [655] | 89 | openneuro.org |
| OpenNeuro: Multi-echo fMRI replication sample of autobiographical memory, prospection and theory of mind reasoning tasks (ds000210) [656] | 31 | openneuro.org |
| OpenNeuro: Multi-echo masking test dataset (ds002156) [657] | 8 | openneuro.org |
| OpenNeuro: Multi-echo simultaneous multislice fMRI dataset: Effect of acquisition parameters on fMRI data (ds004499) [658] | 50 | openneuro.org |
| OpenNeuro: Multiband Multi-Echo Imaging of Simultaneous Oxygenation and Flow Timeseries for Resting State Connectivity (ds000216) [659] | 7 | openneuro.org |
| OpenNeuro: Multiband Multi-Echo Simultaneous ASL/BOLD for task-induced functional MRI (ds000254) [660] | 13 | openneuro.org |
| OpenNeuro: multibandACQtests (ds001399) [661] | 14 | openneuro.org |
| OpenNeuro: multibandCFtests (ds002737) [662] | 2 | openneuro.org |
| OpenNeuro: Multidimensional memory topography in the medial parietal cortex identified from neuroimaging of thousands of daily memory videos (ds004286) [663] | 32 | openneuro.org |
| OpenNeuro: multiFingerRSA (ds001597) [664] | 36 | openneuro.org |
| OpenNeuro: Multiple interactive memory representations underlie the induction of false memory (ds002731) [665] | 59 | openneuro.org |
| OpenNeuro: Multiple-object tracking as atool for parametrically modulating memory reactivation (ds002311) [666] | 23 | openneuro.org |
| OpenNeuro: Multisensory Correlation Detector (ds003922) [667] | 13 | openneuro.org |
| OpenNeuro: Multisubject, multimodal face processing (ds000117) [668] | 240 | openneuro.org |
| OpenNeuro: Music Genre fMRI Dataset (ds003720) [669] | 5 | openneuro.org |
| OpenNeuro: MVPA for motor adaptation (ds004562) [670] | 23 | openneuro.org |
| OpenNeuro: Myconnectome (ds000031) [671] | 45 | openneuro.org |
| OpenNeuro: NameFacePriming (ds001357) [672] | 18 | openneuro.org |
| OpenNeuro: NARPS (ds001734) [673] | 108 | openneuro.org |
| OpenNeuro: narrative listening (ds002979) [674] | 1 | openneuro.org |
| OpenNeuro: Narratives (ds002345) [675] | 425 | openneuro.org |
| OpenNeuro: Naturalistic Neuroimaging Database (ds002837) [676] | 86 | openneuro.org |
| OpenNeuro: negative_template (ds001306) [677] | 17 | openneuro.org |
| OpenNeuro: Neural activity induced by sensory stimulation can drive large-scale cerebrospinal fluid flow during wakefulness in humans (ds004478) [678] | 6 | openneuro.org |
| OpenNeuro: Neural activity induced by sensory stimulation can drive large-scale cerebrospinal fluid flow during wakefulness in humans (ds004484) [679] | 39 | openneuro.org |
| OpenNeuro: Neural activity induced by sensory stimulation can drive large-scale cerebrospinal fluid flow during wakefulness in humans (ds004493) [680] | 16 | openneuro.org |
| OpenNeuro: Neural Bases of Psychological Reactance: An fMRI Study on Dogmatic and Suggestive Health Communication (ds005304) [681] | 35 | openneuro.org |
| OpenNeuro: Neural codes track prior events in a narrative and predict subsequent memory for details (ds005050) [682] | 40 | openneuro.org |
| OpenNeuro: Neural Correlates of Effort-Based Valuation Under Risk (ds003782) [683] | 41 | openneuro.org |
| OpenNeuro: Neural Correlates of Lidocaine Analgesic (NLA) Study (ds005088) [684] | 54 | openneuro.org |
| OpenNeuro: Neural correlates of the LSD experience revealed by multimodal neuroimaging (ds003059) [685] | 15 | openneuro.org |
| OpenNeuro: Neural Differentiation Tracks Improved Recall of Competing Memories Following Interleaved Study and Retrieval Practice (ds001775) [686] | 24 | openneuro.org |
| OpenNeuro: Neural Evidence of the Strategic Choice Between Working Memory and Episodic Memory in Prospective Remembering. (ds001229) [687] | 27 | openneuro.org |
| OpenNeuro: Neural mechanism underlying appearance social comparison (ds000213) [688] | 26 | openneuro.org |
| OpenNeuro: Neural Overlap in Item Representations Across Episodes Impairs Context Memory (ds001430) [689] | 61 | openneuro.org |
| OpenNeuro: Neural pattern change during encoding of a narrative predicts retrospective duration estimates (ds001554) [690] | 23 | openneuro.org |
| OpenNeuro: Neural Processing of Emotional Musical and Nonmusical Stimuli in Depression (ds000171) [691] | 39 | openneuro.org |
| OpenNeuro: Neural reactivity to visual food stimuli is reduced in some areas of the brain during evening hours compared to morning hours: an fMRI study in women (ds004656) [692] | 30 | openneuro.org |
| OpenNeuro: Neural representations of events arise from temporal community structure (ds001621) [693] | 20 | openneuro.org |
| OpenNeuro: Neural representations of others’ traits predict social decisions (ds004128) [694] | 32 | openneuro.org |
| OpenNeuro: Neural responses to naturalistic clips of behaving animals in two different task contexts (ds000233) [695] | 24 | openneuro.org |
| OpenNeuro: Neuroanatomical correlates of approach-avoidance conflict (fMRI) (ds001814) [696] | 35 | openneuro.org |
| OpenNeuro: Neurobiological substrates of Altered State of Consciousness Induced by High Ventilation Breathwork (ds005365) [697] | 2 | openneuro.org |
| OpenNeuro: Neurocognitive aging data release with behavioral, structural, and multi-echo functional MRI measures (ds003592) [698] | 552 | openneuro.org |
| OpenNeuro: neuroCOVID MRI dWI and fMRI with reversal learning (ds005364) [699] | 200 | openneuro.org |
| OpenNeuro: NeuroEngage (ds004996) [700] | 51 | openneuro.org |
| OpenNeuro: Neurogame Project (ds005357) [701] | 45 | openneuro.org |
| OpenNeuro: Neuroharmony sample exanple (ds002936) [702] | 3 | openneuro.org |
| OpenNeuro: Neuroimaging evidence for network sampling theory of human intelligence (ds003148) [703] | 60 | openneuro.org |
| OpenNeuro: Neuroimaging predictors of creativity in healthy adults (ds002330) [704] | 132 | openneuro.org |
| OpenNeuro: neuroloki (ds004283) [705] | 4 | openneuro.org |
| OpenNeuro: Neurophysiological indicators of internal attention: An fMRI–eye-tracking coregistration study (ds003176) [706] | 34 | openneuro.org |
| OpenNeuro: NeuroSpin hMT+ Localizer DATA (MEG & aMRI) (ds003392) [707] | 11 | openneuro.org |
| OpenNeuro: newbi4fmri2020 Localizer (ds003433) [708] | 18 | openneuro.org |
| OpenNeuro: newbi4fmri2020 Main Experiment (ds003434) [709] | 18 | openneuro.org |
| OpenNeuro: newbi4fmri2020 Variant1 Suboptimal Block Designs (ds003438) [710] | 1 | openneuro.org |
| OpenNeuro: newbi4fmri2020 Variant2 Suboptimal Slow Event Related (ds003439) [711] | 1 | openneuro.org |
| OpenNeuro: newbi4fmri2020 Variant3 Caffeine (ds003440) [712] | 1 | openneuro.org |
| OpenNeuro: newbi4fmri2020 Variant4 Motion (ds003441) [713] | 2 | openneuro.org |
| OpenNeuro: newbi4fmri2020 Variant5 Suboptimal Event Related (ds003442) [714] | 1 | openneuro.org |
| OpenNeuro: newbi4fmri2020 Variant6 Adaptation (ds003443) [715] | 1 | openneuro.org |
| OpenNeuro: newbi4fmri2020 Variant7 Prosopagnosia (ds003444) [716] | 1 | openneuro.org |
| OpenNeuro: newbi4fmri2020 Variant8 Resting State (ds003445) [717] | 1 | openneuro.org |
| OpenNeuro: newbi4fmri2020 Variant9 7T (ds003446) [718] | 1 | openneuro.org |
| OpenNeuro: NextBrain Data Extension (ds005422) [719] | 1 | openneuro.org |
| OpenNeuro: NI-edu-data-minimal (ds003965) [720] | 1 | openneuro.org |
| OpenNeuro: NIMH METeR (Multi-Echo Test-Retest) (ds004787) [721] | 19 | openneuro.org |
| OpenNeuro: NIMH-CompyPsych MMI (ds003709) [722] | 51 | openneuro.org |
| OpenNeuro: NKI-sample (ds001021) [723] | 1 | openneuro.org |
| OpenNeuro: NRM2018 PET Grand Challenge Dataset (ds001705) [724] | 10 | openneuro.org |
| OpenNeuro: Number comparison task (ds004400) [725] | 25 | openneuro.org |
| OpenNeuro: NumberlineMarking (ds001299) [726] | 19 | openneuro.org |
| OpenNeuro: Numbers and Letters (ds002712) [727] | 25 | openneuro.org |
| OpenNeuro: NYU Retinotopy Dataset (ds003787) [728] | 64 | openneuro.org |
| OpenNeuro: Object recognition in healthy aging (ORHA) - fMRI (ds005374) [729] | 49 | openneuro.org |
| OpenNeuro: ODC mapper 7T surface coil (ds002295) [730] | 113 | openneuro.org |
| OpenNeuro: Odour-imagery ability is linked to food craving, intake, and adiposity change in humans (ds004327) [731] | 47 | openneuro.org |
| OpenNeuro: Offline Processing in Associative Learning (ds000168) [732] | 35 | openneuro.org |
| OpenNeuro: Offline replay supports planning in human reinforcement learning (ds001612) [733] | 24 | openneuro.org |
| OpenNeuro: OHBM abstract 2020 (ds002367) [734] | 19 | openneuro.org |
| OpenNeuro: OLVSL_ Object-location visual statistical learning (ds001241) [735] | 24 | openneuro.org |
| OpenNeuro: ON-Harmony: A resource for development and comparison of multi-modal brain 3T MRI harmonisation approaches (ds004712) [736] | 7697 | openneuro.org |
| OpenNeuro: Open multimodal iEEG-fMRI dataset from naturalistic stimulation with a short audiovisual film (ds003688) [737] | 63 | openneuro.org |
| OpenNeuro: OpenNeuro ds000248 [738] | 2 | openneuro.org |
| OpenNeuro: Over 100 Task fMRI Dataset (ds002306) [739] | 6 | openneuro.org |
| OpenNeuro: PACT_fMRI (ds004909) [740] | 29 | openneuro.org |
| OpenNeuro: Paingen_placebo (ds004746) [741] | 398 | openneuro.org |
| OpenNeuro: Parallel Adaptation of Symbols, Quantities, and Physical Size (ds001848) [742] | 52 | openneuro.org |
| OpenNeuro: Parallel systems for social and spatial reasoning (ds003814) [743] | 90 | openneuro.org |
| OpenNeuro: ParanoiaStory (ds001338) [744] | 22 | openneuro.org |
| OpenNeuro: Parkinson’s disease, functional connectivity, and cognition (ds004392) [745] | 58 | openneuro.org |
| OpenNeuro: Pattern Separation beyond the Hippocampus: A High-Resolution Whole-Brain Investigation of Mnemonic Discrimination in Healthy Adults (ds002168) [746] | 96 | openneuro.org |
| OpenNeuro: PE-Update (ds003835) [747] | 24 | openneuro.org |
| OpenNeuro: PenaltyKik.02 (ds003345) [748] | 75 | openneuro.org |
| OpenNeuro: Perception of vowel sounds in children with autism spectrum disorders and typically developing children (MEG/ERF study) (ds005234) [749] | 74 | openneuro.org |
| OpenNeuro: Perceptual decisions result from the continuous accumulation of memory and sensory evidence (ds001614) [750] | 31 | openneuro.org |
| OpenNeuro: Perinatal Stroke (ds004498) [751] | 14 | openneuro.org |
| OpenNeuro: Personally familiar faces (ds001297) [752] | 61 | openneuro.org |
| OpenNeuro: phfMRI_Control_Tasks (ds001344) [753] | 30 | openneuro.org |
| OpenNeuro: Phonological memory in sign language relies on the visuomotor neural system outside the left hemisphere language network (ds000237) [754] | 13 | openneuro.org |
| OpenNeuro: Physiological Contribution in Spontaneous Oscillations: An Approximate Quality - Assurance Index for Resting-State fMRI Signals (ds000172) [755] | 25 | openneuro.org |
| OpenNeuro: Picture-Word Interference Dataset (ds005279) [756] | 30 | openneuro.org |
| OpenNeuro: plp_nf1_dMRI_fMRI (ds003027) [757] | 215 | openneuro.org |
| OpenNeuro: Polarization Dataset (ds003095) [758] | 38 | openneuro.org |
| OpenNeuro: POLEX (ds005375) [759] | 58 | openneuro.org |
| OpenNeuro: Political Moralization (PMM) (ds005040) [760] | 50 | openneuro.org |
| OpenNeuro: POP (ds005017) [761] | 39 | openneuro.org |
| OpenNeuro: Positron emission tomography (PET) quantification in healthy humans of cyclooxygenase-2 (COX-2), a potential biomarker of neuroinflammation (ds004869) [762] | 27 | openneuro.org |
| OpenNeuro: Postnatal Affective MRI Dataset (ds003136) [763] | 25 | openneuro.org |
| OpenNeuro: Pragmatic Language (ds003481) [764] | 145 | openneuro.org |
| OpenNeuro: Pre-adolescents Exposure to Manganese (ds000200) [765] | 13 | openneuro.org |
| OpenNeuro: Pre-Post rehabilitation fMRI data of post-stroke patients. (ds003999) [766] | 42 | openneuro.org |
| OpenNeuro: Predictive Processing in the Auditory Cortex measured at 7T (ds004928) [767] | 30 | openneuro.org |
| OpenNeuro: Prefrontal-Subcortical Pathways Mediating Successful Emotion Regulation (ds000108) [768] | 34 | openneuro.org |
| OpenNeuro: Preschool Anxiety Disorders (ds000144) [769] | 45 | openneuro.org |
| OpenNeuro: Prestimulus Exp1 (ds001840) [770] | 24 | openneuro.org |
| OpenNeuro: Prestimulus Exp2 (ds001608) [771] | 21 | openneuro.org |
| OpenNeuro: Probability Decision-making Task with ambiguity (ds004917) [772] | 104 | openneuro.org |
| OpenNeuro: PROBE iEEG (ds003078) [773] | 12 | openneuro.org |
| OpenNeuro: Processing of frequency and location in human subcortical auditory structures (ds004835) [774] | 14 | openneuro.org |
| OpenNeuro: Project_larynx (ds002634) [775] | 40 | openneuro.org |
| OpenNeuro: Prospection (ds002835) [776] | 26 | openneuro.org |
| OpenNeuro: Protecting the Aging Brain (PAgB) (ds002549) [777] | 4 | openneuro.org |
| OpenNeuro: Protecting the Aging Brain - Diet-Study (ds003437) [778] | 36 | openneuro.org |
| OpenNeuro: Protecting the Aging Brain, Bolus-Study (ds003453) [779] | 156 | openneuro.org |
| OpenNeuro: Protecting the Aging Brain, Case-Study (ds003455) [780] | 1 | openneuro.org |
| OpenNeuro: Queensland Twin Adolescent Brain (QTAB) (ds004146) [781] | 8775 | openneuro.org |
| OpenNeuro: Queensland Twin IMaging (QTIM) (ds004169) [782] | 1342 | openneuro.org |
| OpenNeuro: Rat_rest_STZ (ds003520) [783] | 54 | openneuro.org |
| OpenNeuro: Rates of cerebral protein synthesis and memory formation during sleep (ds004731) [784] | 35 | openneuro.org |
| OpenNeuro: Rates of cerebral protein synthesis in stages of sleep (ds004733) [785] | 18 | openneuro.org |
| OpenNeuro: Rates of cerebral protein synthesis in subjects with fragile X syndrome (ds004654) [786] | 28 | openneuro.org |
| OpenNeuro: Raw data for Engaging in word recognition elicits highly specific modulations in visual cortex (ds004489) [787] | 29 | openneuro.org |
| OpenNeuro: Reading-related functional activity in children with isolated OpenNeuro: Real World Table Tennis (ds004505) [788] | 25 | openneuro.org |
| OpenNeuro: Reconstructing Faces from fMRI Patterns using Deep Generative Neural Networks. (ds001761) [789] | 37 | openneuro.org |
| OpenNeuro: Refresh my memory: Episodic memory reinstatements intrude on working memory maintenance (ds001576) [790] | 36 | openneuro.org |
| OpenNeuro: Reinforcement-Learning Generalization (ds005230) [791] | 44 | openneuro.org |
| OpenNeuro: Reinstated episodic context guides sampling-based decisions for reward (ds001607) [792] | 32 | openneuro.org |
| OpenNeuro: reinstatement_fidelity (ds002000) [793] | 21 | openneuro.org |
| OpenNeuro: Relating visual production and recognition of objects in human visual cortex (ds002241) [794] | 31 | openneuro.org |
| OpenNeuro: Reliability of taskbased fMRI in the dorsal horn of the human spinal cord (ds004926) [795] | 80 | openneuro.org |
| OpenNeuro: Repetition of Computer Security Warnings Results in Differential Repetition Suppression Effects as Revealed with Functional MRI (ds002363) [796] | 22 | openneuro.org |
| OpenNeuro: Response inhibition and selective attention in adults and children with and without ADHD (ds003500) [797] | 65 | openneuro.org |
| OpenNeuro: rest_eye (ds004158) [798] | 40 | openneuro.org |
| OpenNeuro: Resting State - TMS (ds001832) [799] | 16 | openneuro.org |
| OpenNeuro: Resting State fMRI study of non bothersome tinnitus (ds002896) [800] | 38 | openneuro.org |
| OpenNeuro: Resting State Perfusion in Healthy Aging (ds000240) [801] | 63 | openneuro.org |
| OpenNeuro: Resting state with closed eyes for patients with depression and healthy participants (ds002748) [802] | 72 | openneuro.org |
| OpenNeuro: Resting-state fMRI data acquired before and after a course of infra-low frequency neurofeedback (ds004101) [803] | 9 | openneuro.org |
| OpenNeuro: Resting-state fMRI signals contain spectral signatures of local hemodynamic response timing (ds004645) [804] | 15 | openneuro.org |
| OpenNeuro: Resting-state for 34 younger and 28 older adults (ds003871) [805] | 62 | openneuro.org |
| OpenNeuro: Retrieval practice facilitates memory updating by enhancing and differentiating medial prefrontal cortex representations (ds002773) [806] | 19 | openneuro.org |
| OpenNeuro: Retrospective Task/Rest fMRI Data from Tumor Patients (ds005003) [807] | 65 | openneuro.org |
| OpenNeuro: Reward biases spontaneous neural reactivation during sleep (ds003574) [808] | 18 | openneuro.org |
| OpenNeuro: rewardBeast (ds002316) [809] | 36 | openneuro.org |
| OpenNeuro: rewardBeast (ds002738) [810] | 36 | openneuro.org |
| OpenNeuro: RF shimming in the cervical spinal cord at 7T (ds004906) [811] | 45 | openneuro.org |
| OpenNeuro: Rhyme judgment (ds000003) [812] | 26 | openneuro.org |
| OpenNeuro: RID (ds004406) [813] | 23 | openneuro.org |
| OpenNeuro: Rivalry_Tagging (ds002001) [814] | 10 | openneuro.org |
| OpenNeuro: Robust functional mapping of layer-selective responses in human lateral geniculate nucleus with high-resolution 7T fMRI (ds002672) [815] | 13 | openneuro.org |
| OpenNeuro: Robust joint registration of multiple stains and MRI for multimodal 3D histology reconstruction: Application to the Allen human brain atlas (ds003590) [816] | 1 | openneuro.org |
| OpenNeuro: Route Learning (ds000217) [817] | 123 | openneuro.org |
| OpenNeuro: Royal Brisbane_TOFMRA_Intracranial Aneurysm_Database (ds005096) [818] | 126 | openneuro.org |
| OpenNeuro: RPN-signature_Study1 (ds002608) [819] | 41 | openneuro.org |
| OpenNeuro: RPN-signature_Study2 (ds002609) [820] | 234 | openneuro.org |
| OpenNeuro: rsfMRI_single_session_EEG_NF (ds001408) [821] | 104 | openneuro.org |
| OpenNeuro: Rule learning in adolescents at clinical high risk for psychosis shows altered patterns of activation (ds001371) [822] | 47 | openneuro.org |
| OpenNeuro: S-cone_MotionInDepth_fMRI (ds001912) [823] | 16 | openneuro.org |
| OpenNeuro: SC MRI dataset (ds001780) [824] | 1 | openneuro.org |
| OpenNeuro: ScanTrain (ds003659) [825] | 3 | openneuro.org |
| OpenNeuro: Scene Perception (ds000149) [826] | 15 | openneuro.org |
| OpenNeuro: ScenePerceptionAndParallelism (ds003950) [827] | 42 | openneuro.org |
| OpenNeuro: Schematic narrative perception and recall (intact) (ds001510) [828] | 31 | openneuro.org |
| OpenNeuro: Schematic narrative perception and recall (scrambled) (ds001511) [829] | 13 | openneuro.org |
| OpenNeuro: SCNU-Mandarin-Cantonese-dataset (ds005139) [830] | 27 | openneuro.org |
| OpenNeuro: sEEG Forced Two-Choice Task (ds004473) [831] | 24 | openneuro.org |
| OpenNeuro: Selective attention sharpens population receptive fields in human auditory cortex (ds004815) [832] | 32 | openneuro.org |
| OpenNeuro: semantic_encoding (ds004341) [833] | 56 | openneuro.org |
| OpenNeuro: Sequence pilot: multiecho and multiband fMRI (ds005085) [834] | 10 | openneuro.org |
| OpenNeuro: Sequence test for multiband DWI and magnetization transfer sequence (ds005134) [835] | 4 | openneuro.org |
| OpenNeuro: Sequential Inference VBM (ds000222) [836] | 79 | openneuro.org |
| OpenNeuro: SerumGreyMatterCorticalThickness (ds002380) [837] | 143 | openneuro.org |
| OpenNeuro: Shanxi Enculturation (ds004866) [838] | 30 | openneuro.org |
| OpenNeuro: Shared neural codes for visual and semantic information about familiar faces in a common representational space (ds003834) [839] | 14 | openneuro.org |
| OpenNeuro: SharedStates (ds002547) [840] | 29 | openneuro.org |
| OpenNeuro: Sharpening of Hierarchical Visual Feature Representations of Blurred Images (ds003661) [841] | 30 | openneuro.org |
| OpenNeuro: Sherlock (ds001132) [842] | 16 | openneuro.org |
| OpenNeuro: Sherlock_Merlin (ds001110) [843] | 38 | openneuro.org |
| OpenNeuro: Short-term consumption of sucralose with, but not without, carbohydrate impairs neural and metabolic sensitivity to sugar (ds002419) [844] | 48 | openneuro.org |
| OpenNeuro: Simon task (ds000101) [845] | 21 | openneuro.org |
| OpenNeuro: simpcomp_rawdata (ds002905) [846] | 18 | openneuro.org |
| OpenNeuro: Simulated motion artifacts based on the (MR-ART) dataset (https://openneuro.org/datasets/ds004173/versions/1.0.2) (ds004795) [847] | 592 | openneuro.org |
| OpenNeuro: Simultaneous Brain and Spinal Cord at rest: an fMRI dataset (ds005075) [848] | 31 | openneuro.org |
| OpenNeuro: Simultaneous cortical, subcortical, and brainstem mapping of sensory activation (ds005009) [849] | 15 | openneuro.org |
| OpenNeuro: Simultaneous EEG and fMRI signals during sleep from humans (ds003768) [850] | 33 | openneuro.org |
| OpenNeuro: Simultaneous EEG-fMRI - Confidence in perceptual decisions (ds002739) [851] | 25 | openneuro.org |
| OpenNeuro: Single Dose Intranasal Oxytocin Administration: Data from Healthy Younger and Older Adults (ds004725) [852] | 87 | openneuro.org |
| OpenNeuro: singleFingerRSA (ds001233) [853] | 36 | openneuro.org |
| OpenNeuro: SixthSense (ds004359) [854] | 57 | openneuro.org |
| OpenNeuro: Smiley (ds002711) [855] | 30 | openneuro.org |
| OpenNeuro: Sniffing the Human Body-Volatile Hexadecanal Blocks Aggression in Men but Triggers Aggression in Women (ds003791) [856] | 49 | openneuro.org |
| OpenNeuro: SoCal Kinesia and Incentivization for Parkinson’s Disease (SKIP): Active Escape (ds005266) [857] | 68 | openneuro.org |
| OpenNeuro: SoCal Kinesia and Incentivization for Parkinson’s Disease (SKIP): Approach-Avoid (ds005265) [858] | 78 | openneuro.org |
| OpenNeuro: SoCal Kinesia and Incentivization for Parkinson’s Disease (SKIP): Incentivized Reaching (ds005263) [859] | 68 | openneuro.org |
| OpenNeuro: SoCal Kinesia and Incentivization for Parkinson’s Disease (SKIP): Ultra-High Field Functional Connectivity (ds005264) [860] | 63 | openneuro.org |
| OpenNeuro: Social cognitive tasks (animate movement task, moral judgment task, false belief task) (ds000109) [861] | 36 | openneuro.org |
| OpenNeuro: Social Decision-Making Intertemporal Choice Task Dataset (ds001882) [862] | 20 | openneuro.org |
| OpenNeuro: Social Decision-Making Risky Choice Task Dataset (ds001883) [863] | 21 | openneuro.org |
| OpenNeuro: Social interaction dyads (ds004542) [864] | 20 | openneuro.org |
| OpenNeuro: Social predictive coding (ds001105) [865] | 28 | openneuro.org |
| OpenNeuro: Social Processes Initiative in Neurobiology of the Schizophrenia(s) Traveling Human Phantoms (ds003011) [866] | 48 | openneuro.org |
| OpenNeuro: Social Reward and Nonsocial Reward Processing Across the Adult Lifespan: An Interim Multi-echo fMRI and Diffusion Dataset (ds005123) [867] | 223 | openneuro.org |
| OpenNeuro: Social Reward Processing and Decision Making in Younger and Older Adults (ds003745) [868] | 100 | openneuro.org |
| OpenNeuro: SocialBrain (ds001339) [869] | 28 | openneuro.org |
| OpenNeuro: Somatosensory phase-encoded bilateral full-body light touch stimulation (ds003089) [870] | 20 | openneuro.org |
| OpenNeuro: SONG dataset (ds004592) [871] | 27 | openneuro.org |
| OpenNeuro: Spatial distribution of hand-grasp motor task activity in spinal cord functional magnetic resonance imaging (ds004616) [872] | 50 | openneuro.org |
| OpenNeuro: Speech disfluencies: Neurophysiological aspect in normal population (ds003469) [873] | 81 | openneuro.org |
| OpenNeuro: SpiDa-MRI-neuroimaging dataset (ds004630) [874] | 49 | openneuro.org |
| OpenNeuro: Spinal Cord Head Positions (ds004507) [875] | 30 | openneuro.org |
| OpenNeuro: Spinal stimulation stepping and standing dataset (ds001839) [876] | 6 | openneuro.org |
| OpenNeuro: sports_betting_study (ds001247) [877] | 43 | openneuro.org |
| OpenNeuro: Stanford Child and Adult Checkerboard Retinotopy Dataset (ds004440) [878] | 49 | openneuro.org |
| OpenNeuro: Stat Episodic (ds002144) [879] | 107 | openneuro.org |
| OpenNeuro: State representation pictures (ds001218) [880] | 30 | openneuro.org |
| OpenNeuro: Stereotactic Neurosurgery Dataset (SNSX) (ds004470) [881] | 32 | openneuro.org |
| OpenNeuro: StimDisc (ds002013) [882] | 4 | openneuro.org |
| OpenNeuro: Stimulation of the dorsolateral prefrontsal cortex modulates brain cue reactivity to reward(un)availability (ds004102) [883] | 64 | openneuro.org |
| OpenNeuro: Stop-signal task with spoken & manual responses (ds000007) [884] | 40 | openneuro.org |
| OpenNeuro: Stop-signal task with unconditional and conditional stopping (ds000008) [885] | 28 | openneuro.org |
| OpenNeuro: Stress-associated brain activation across the hormonal contraceptive cycle (ds003151) [886] | 40 | openneuro.org |
| OpenNeuro: Stroke Outcome Optimization Project (SOOP) (ds004889) [887, 888] | 3427 | openneuro.org |
| OpenNeuro: Stroop Task (ds000164) [889] | 28 | openneuro.org |
| OpenNeuro: Structural (t1) images of 136 young healthy adults; study of effects of chronotype, sleep quality and daytime sleepiness on brain structure. (ds003826) [890] | 136 | openneuro.org |
| OpenNeuro: Structural brain network of gifted children (ds002726) [891] | 29 | openneuro.org |
| OpenNeuro: Subcortical DMN functional connectivity (ds003716) [892] | 1 | openneuro.org |
| OpenNeuro: Subject Data (ds001386) [893] | 42 | openneuro.org |
| OpenNeuro: SUDMEX_CONN: The Mexican dataset of cocaine use disorder patients. (ds003346) [894] | 144 | openneuro.org |
| OpenNeuro: SUDMEX_TMS (ds003037) [895] | 156 | openneuro.org |
| OpenNeuro: Summed social cognition: additive neural representations of situations, mental states, and actions (ds004226) [896] | 28 | openneuro.org |
| OpenNeuro: Sustaining wakefulness: Brainstem connectivity in human consciousness (ds004640) [897] | 2 | openneuro.org |
| OpenNeuro: SVNDL anatomical data (ds001972) [898] | 119 | openneuro.org |
| OpenNeuro: Syllable level speech sequencing (ds001525) [899] | 17 | openneuro.org |
| OpenNeuro: Symmetry & Luminance BOLD fMRI (ds004715) [900] | 11 | openneuro.org |
| OpenNeuro: Sympathovagal quotient and functional connectivity of control networks are related to gut Ruminococcaceae abundance in healthy men (ds004648) [901] | 88 | openneuro.org |
| OpenNeuro: T1-weighted structural MRI study of cannabis users at baseline and 3 years follow up (ds000174) [902] | 84 | openneuro.org |
| OpenNeuro: Target processing in overt serial visual search involves the dorsal attention network: A fixation-based event-related fMRI study. (ds003470) [903] | 20 | openneuro.org |
| OpenNeuro: Targeting Dynamic Facial Processing Mechanisms in Superior Temporal Sulcus Using fMRI Neurofeedback (ds004141) [904] | 20 | openneuro.org |
| OpenNeuro: Task-Dependent Effort-Induced Connectivity (ds002938) [905] | 30 | openneuro.org |
| OpenNeuro: Task-related concurrent but opposite modulations of overlapping functional networks as revealed by spatial ICA (ds000122) [906] | 17 | openneuro.org |
| OpenNeuro: Taste Quality Representation in the Human Brain (ds002995) [907] | 24 | openneuro.org |
| OpenNeuro: Tasting Pictures: Viewing Images of Foods Evokes Taste-Quality-Specific Activity in Gustatory Insular Cortex (ds003340) [908] | 20 | openneuro.org |
| OpenNeuro: Temporal Dynamics of Emotional Music (ds003085) [909] | 39 | openneuro.org |
| OpenNeuro: Temporal Lobe Epilepsy - UNAM (ds004469) [910] | 66 | openneuro.org |
| OpenNeuro: Temporal SNR optimization through RF coil combination in fMRI: The more, the better? - DATASET (ds003777) [911] | 4 | openneuro.org |
| OpenNeuro: test (ds001566) [912] | 1 | openneuro.org |
| OpenNeuro: Test (ds003714) [913] | 1 | openneuro.org |
| OpenNeuro: test (ds005069) [914] | 1 | openneuro.org |
| OpenNeuro: test (ds005072) [915] | 1 | openneuro.org |
| OpenNeuro: Test dataset for XCP software (ds001595) [916] | 2 | openneuro.org |
| OpenNeuro: Test-GEIER (ds001728) [917] | 1 | openneuro.org |
| OpenNeuro: Test-retest reliability of multi-metabolite edited MRS at 3T using PRESS and sLASER (ds005371) [918] | 28 | openneuro.org |
| OpenNeuro: TEST1 (ds002743) [919] | 3 | openneuro.org |
| OpenNeuro: testrun (ds002153) [920] | 1 | openneuro.org |
| OpenNeuro: The Alice Dataset: fMRI Dataset to Study Natural Language Comprehension in the Brain (ds002322) [921] | 26 | openneuro.org |
| OpenNeuro: The brain hierarchically represents the past and future during multistep anticipation (ds005125) [922] | 34 | openneuro.org |
| OpenNeuro: The brain of Chris (ds001037) [923] | 1 | openneuro.org |
| OpenNeuro: The Contributionsof Eye Gaze Fixations and Target-Lure Similarity to Behavioral and fMRI Indices of Pattern Separation and Pattern Completion (ds003711) [924] | 70 | openneuro.org |
| OpenNeuro: The Dallas Lifespan Brain Study (ds004856) [925] | 2524 | openneuro.org |
| OpenNeuro: The energetic costs of the human connectome (ds004513) [926] | 29 | openneuro.org |
| OpenNeuro: The FreeSurfer Maintenance Dataset (ds004958) [927] | 1333 | openneuro.org |
| OpenNeuro: The generality of self-control (ds000009) [928] | 48 | openneuro.org |
| OpenNeuro: The heterogeneity in retrieved relations between the personality trait ’Harm avoidance’ and gray matter volumes due to variations in the VBM and ROI labeling processing settings (ds000202) [929] | 95 | openneuro.org |
| OpenNeuro: The human Voice Areas: spatial organisation and inter-individual variability in temporal and extra-temporal cortices (ds000158) [930] | 217 | openneuro.org |
| OpenNeuro: The impact of handedness on the neural correlates during kinesthetic motor imagery: a FMRI study (ds003612) [931] | 51 | openneuro.org |
| OpenNeuro: The influence of heart rate variability biofeedback on cardiac regulation and functional brain connectivity (ds003357) [932] | 64 | openneuro.org |
| OpenNeuro: The language network reemerges during recovery from severe traumatic brain injury (ds002675) [933] | 32 | openneuro.org |
| OpenNeuro: The medial temporal lobe supports mnemonic discrimination for event duration (ds002655) [934] | 70 | openneuro.org |
| OpenNeuro: The Midnight Scan Club (MSC) dataset (ds000224) [935] | 203 | openneuro.org |
| OpenNeuro: The MN dataset (ds004650) [936] | 3 | openneuro.org |
| OpenNeuro: The Neural Basis of Visual Shape Completion in Schizophrenia and Bipolar Disorder (ds005073) [937] | 124 | openneuro.org |
| OpenNeuro: The neural dynamics associated with computational complexity (ds005427) [938] | 40 | openneuro.org |
| OpenNeuro: The neural representation of visually evoked emotion is high-dimensional, categorical, and distributed across transmodal brain regions (ds002425) [939] | 45 | openneuro.org |
| OpenNeuro: The neurocognitive role of working memory load when Pavlovian motivational control affects instrumental learning (ds004647) [940] | 44 | openneuro.org |
| OpenNeuro: The Phantom of Bern: repeated scans of two volunteers with eight different combinations of MR sequence parameters (ds004560) [941] | 18 | openneuro.org |
| OpenNeuro: The physiological effects of non-invasive brain stimulation fundamentally differ across the human cortex (ds001927) [942] | 69 | openneuro.org |
| OpenNeuro: The Reading Brain Project L1 Adults (ds003974) [943] | 52 | openneuro.org |
| OpenNeuro: The Reading Brain Project L2 Adults (ds003872) [944] | 56 | openneuro.org |
| OpenNeuro: The Reading Brain Project L2 Adults (ds003988) [945] | 56 | openneuro.org |
| OpenNeuro: The role of superstition of cognitive control during neurofeedback training - part 1 (ds004556) [946] | 106 | openneuro.org |
| OpenNeuro: The role of superstition of cognitive control during neurofeedback training - part 2 (ds004557) [947] | 70 | openneuro.org |
| OpenNeuro: The spatiotemporal neural dynamics of object recognition for natural images and line drawings (fMRI) (ds004331) [948] | 29 | openneuro.org |
| OpenNeuro: The Stockholm Sleepy Brain Study: Effects of Sleep Deprivation on Cognitive and Emotional Processing in Young and Old (ds000201) [949] | 253 | openneuro.org |
| OpenNeuro: TheVirtualBrain Macaque MRI (ds001875) [950] | 9 | openneuro.org |
| OpenNeuro: THINGS-fMRI (ds004192) [951] | 27 | openneuro.org |
| OpenNeuro: THINGS-MEG (ds004212) [952] | 4 | openneuro.org |
| OpenNeuro: Think Like an Expert (ds003233) [953] | 123 | openneuro.org |
| OpenNeuro: thoughtExperiment (ds001419) [954] | 1 | openneuro.org |
| OpenNeuro: Tidying Up White Matter: Neuroplastic Transformations in Sensorimotor Tracts following Slackline Skill Acquisition (ds003138) [955] | 159 | openneuro.org |
| OpenNeuro: TMS-EEG-MRI-fMRI-DWI data on paired associative stimulation and connectivity (Shirley Ryan AbilityLab, Chicago, IL) (ds004024) [956] | 13 | openneuro.org |
| OpenNeuro: ToM following strong vs weak priors (ds002793) [957] | 28 | openneuro.org |
| OpenNeuro: TOME-Go2022VestibularMRI (ds004038) [958] | 31 | openneuro.org |
| OpenNeuro: Top-down attention impacts neural dynamics during narratives with overlapping event scripts (ds004631) [959] | 38 | openneuro.org |
| OpenNeuro: TractoInferno: A large-scale, open-source, multi-site database for machine learning dMRI tractography (ds003900) [960] | 1 | openneuro.org |
| OpenNeuro: Training of loss aversion modulates neural sensitivity toward potential gains (ds000053) [961] | 59 | openneuro.org |
| OpenNeuro: trait-role (ds002294) [962] | 40 | openneuro.org |
| OpenNeuro: Transdiagnostic Connectome Project (ds005237) [963] | 482 | openneuro.org |
| OpenNeuro: Transposition confusability during visual word recognition (ds003569) [964] | 25 | openneuro.org |
| OpenNeuro: Trial timing for multivariate pattern analysis (ds000238) [965] | 70 | openneuro.org |
| OpenNeuro: Triple Dissociation Revisited (ds004086) [966] | 58 | openneuro.org |
| OpenNeuro: Truecrime (ds004965) [967] | 133 | openneuro.org |
| OpenNeuro: Twilight Zone Movie Watching Dataset (ds001145) [968] | 24 | openneuro.org |
| OpenNeuro: Two sessions of resting state with closed eyes for patients with depression in treatment course (NFB, CBT or No treatment groups) (ds003007) [969] | 43 | openneuro.org |
| OpenNeuro: UCLA Consortium for Neuropsychiatric Phenomics LA5c Study (ds000030) [970] | 265 | openneuro.org |
| OpenNeuro: UltraCortex: Submillimeter Ultra-High Field 9.4T Brain MR Image Collection and Manual Cortical Segmentations (ds005216) [971] | 86 | openneuro.org |
| OpenNeuro: Unexplained Repeated Pregnancy Loss is Associated with Altered Perceptual and Brain Responses to Men’s Body-Odor (ds002717) [972] | 107 | openneuro.org |
| OpenNeuro: Unilateral Glaucoma 3T dMRI (ds001743) [973] | 12 | openneuro.org |
| OpenNeuro: Unnamed Dataset (ds001551) [974] | 34 | openneuro.org |
| OpenNeuro: Unnamed Dataset (ds002732) [975] | 30 | openneuro.org |
| OpenNeuro: Utilizing Amide Proton Transfer Technique to Characterise Diffuse Gliomas Based on WHO 2021 Classification of CNS Tumors (ds004717) [976] | 294 | openneuro.org |
| OpenNeuro: Valence processing differs across stimulus modalities (Multi-echo) (ds001491) [977] | 20 | openneuro.org |
| OpenNeuro: Valuation of peers’ safe choices is associated with substance-naivete in adolescents’ (ds003096) [978] | 31 | openneuro.org |
| OpenNeuro: Value generalization in human avoidance learning (ds000249) [979] | 26 | openneuro.org |
| OpenNeuro: VEPCON: Source imaging of high-density visual evoked potentials with multi-scale brain parcellations and connectomes (ds003505) [980] | 20 | openneuro.org |
| OpenNeuro: Vicarious Punishment of Moral Violations in Naturalistic Drama Narratives OpenNeuro: Viewing_food_cues (ds002270) [981] | 19 | openneuro.org |
| OpenNeuro: Violation Differentiation (ds001926) [982] | 128 | openneuro.org |
| OpenNeuro: Visser et al. 2015 Psychoneuroendocrinology (ds003554) [983] | 41 | openneuro.org |
| OpenNeuro: Visser, Scholte & Kindt (2011) Journal of Neuroscience (ds003553) [984] | 19 | openneuro.org |
| OpenNeuro: Visser, Scholte, Beemsterboer, & Kindt (2013) Nature Neuroscience (ds003550) [985] | 38 | openneuro.org |
| OpenNeuro: Visual and audiovisual speech perception associated with increased functional connectivity between sensory and motor regions (ds003717) [986] | 120 | openneuro.org |
| OpenNeuro: Visual and auditory brain areas share a representational structure that supports emotion perception: fMRI data (ds003715) [987] | 59 | openneuro.org |
| OpenNeuro: Visual ECoG dataset (ds004194) [988] | 14 | openneuro.org |
| OpenNeuro: Visual Illusion Reconstruction (ds004670) [989] | 212 | openneuro.org |
| OpenNeuro: Visual image reconstruction (ds000255) [990] | 6 | openneuro.org |
| OpenNeuro: Visual imagery and false memory for pictures (ds000203) [991] | 26 | openneuro.org |
| OpenNeuro: Visual object recognition (ds000105) [992] | 6 | openneuro.org |
| OpenNeuro: Visual Oddball Task (256 channels) (ds002578) [993] | 2 | openneuro.org |
| OpenNeuro: Visual working memory: Study one Task fMRI and Behavioural response (ds001634) [994] | 19 | openneuro.org |
| OpenNeuro: Visual working memory: Study two Task fMRI and Behavioural response (ds001635) [995] | 16 | openneuro.org |
| OpenNeuro: Visuomotor Rotation Adaptation Experiment (ds004021) [996] | 64 | openneuro.org |
| OpenNeuro: vocal task (ds003146) [997] | 33 | openneuro.org |
| OpenNeuro: Washington University 120 (ds000243) [998] | 120 | openneuro.org |
| OpenNeuro: Weill Cornell Medicine Multi-echo (WCM-ME) Dataset (ds005118) [999] | 12 | openneuro.org |
| OpenNeuro: When my wrongs are worse than yours: behavioral and neural asymmetries in first-person and third-person perspectives of accidents (ds002250) [1000] | 20 | openneuro.org |
| OpenNeuro: Which multiband factor should you choose for your resting-state fMRI study? The Emory Multiband Dataset (ds003540) [1001] | 32 | openneuro.org |
| OpenNeuro: Who can afford self-control? The neural efficiency mechanism explains effective self-regulation of behavior (ds000148) [1002] | 147 | openneuro.org |
| OpenNeuro: Whole-brain background-suppressed pCASL MRI with 1D-accelerated 3D RARE Stack-Of-Spirals Readout- Dataset 1 (ds000234) [1003] | 5 | openneuro.org |
| OpenNeuro: Whole-brain background-suppressed pCASL MRI with 1D-accelerated 3D RARE Stack-Of-Spirals Readout- Dataset 2 (ds000235) [1004] | 4 | openneuro.org |
| OpenNeuro: Whole-brain background-suppressed pCASL MRI with 1D-accelerated 3D RARE Stack-Of-Spirals Readout- Dataset 3 (ds000236) [1005] | 18 | openneuro.org |
| OpenNeuro: Widespread frontoparietal fMRI activity is greatly affected by changes in criterion placement, not discriminability, during recognition memory and visual detection tests (ds004692) [1006] | 59 | openneuro.org |
| OpenNeuro: WIRED ICM Sample Dataset - Workshop on Intracranial Recordings in Humans, Epilepsy, DBS (ds004993) [1007] | 4 | openneuro.org |
| OpenNeuro: WMFS (ds005148) [1008] | 16 | openneuro.org |
| OpenNeuro: Word and object processing (ds000107) [1009] | 49 | openneuro.org |
| OpenNeuro: Working Memory and Reward in Adults (ds002687) [1010] | 24 | openneuro.org |
| OpenNeuro: Working Memory and Reward in Children with and without Attention Deficit Hyperactivity Disorder (ADHD) (ds002424) [1011] | 79 | openneuro.org |
| OpenNeuro: Working memory in healthy and schizophrenic individuals (ds000115) [1012] | 99 | openneuro.org |
| OpenNeuro: XCP_WALKTHROUGH (ds004450) [1013] | 3 | openneuro.org |
| OpenNeuro: Yale Resting State fMRI/Pupillometry: Arousal Study (ds003673) [1014] | 27 | openneuro.org |
| OpenNeuro: YanDataBIDS (ds002750) [1015] | 3 | openneuro.org |
| PANORAMA [33, 1016, 106, 53] | 482 | panorama.grand-challenge.org |
| PanSegData [1017] | 767 | osf.io |
| PANTHER 2025 (diagnostic MRI) [1018, 1019] | 92 | zenodo.org |
| PANTHER 2025 (MR-Linac MRI) [1018, 1019] | 50 | zenodo.org |
| PENGWIN 2024 [1020] | 100 | zenodo.org |
| Predicts Cortical Synchronization (ds004775) [1021] | 28 | openneuro.org |
| PROMISE12 [1022] | 80 | promise12.grand-challenge.org |
| Prostate158 [1023, 1024] | 365 | prostate158.grand-challenge.org |
| PSMA-PET-CT-Lesions (autoPET III) [1025] | 1194 | www.cancerimagingarchive.net |
| Pulmonary Arteries and Veins Segmentation in Lung [1026] | 106 | www.kaggle.com |
| RHUH-GBM [1027] | 600 | www.cancerimagingarchive.net |
| RibFrac [101, 102] | 660 | ribfrac.grand-challenge.org |
| SEG.A. 2023 [1028, 1029, 107, 56, 1030, 1031, 1032] | 56 | multicenteraorta.grand-challenge.org |
| SegRap2023 [1033] | 120 | segrap2023.grand-challenge.org |
| SegTHOR [1034] | 60 | competitions.codalab.org |
| SKM-TEA [1035] | 310 | aimi.stanford.edu |
| spelling deficits and dyslexia (ds003126) [1036] | 58 | openneuro.org |
| SPIDER [1037, 1038] | 447 | zenodo.org |
| Spine-Mets-CT-SEG [1039] | 55 | www.cancerimagingarchive.net |
| StructSeg 2019 Task 1 | 50 | structseg2019.grand-challenge.org |
| StructSeg 2019 Task 3 | 50 | structseg2019.grand-challenge.org |
| TCIA: 4D-Lung [1040, 1041, 1042, 1043] | 5885 | www.cancerimagingarchive.net |
| TCIA: AAPM-RT-MAC [1044, 1045] | 55 | www.cancerimagingarchive.net |
| TCIA: ACRIN-6698 [221, 1046, 1047] | 11362 | www.cancerimagingarchive.net |
| TCIA: ACRIN-Contralateral-Breast-MR [1048, 1049] | 8410 | www.cancerimagingarchive.net |
| TCIA: ACRIN-FLT-Breast [1050, 1051] | 1121 | www.cancerimagingarchive.net |
| TCIA: ACRIN-NSCLC-FDG-PET [1052, 1053] | 2613 | www.cancerimagingarchive.net |
| TCIA: Adrenal-ACC-Ki67-Seg [1054, 1055] | 124 | www.cancerimagingarchive.net |
| TCIA: Advanced-MRI-Breast-Lesions [1056] | 4825 | www.cancerimagingarchive.net |
| TCIA: Anti-PD-1_Lung [1057] | 546 | www.cancerimagingarchive.net |
| TCIA: Anti-PD-1_MELANOMA [1058] | 1208 | www.cancerimagingarchive.net |
| TCIA: Breast-Cancer-Screening-DBT [1059, 1060] | 22014 | www.cancerimagingarchive.net |
| TCIA: BREAST-DIAGNOSIS [1061] | 262 | www.cancerimagingarchive.net |
| TCIA: Breast-MRI-NACT-Pilot [218, 1062, 1063, 1064, 1065, 1066] | 990 | www.cancerimagingarchive.net |
| TCIA: C4KC-KiTS [1067, 107] | 411 | www.cancerimagingarchive.net |
| TCIA: CC-Tumor-Heterogeneity [1068, 1069, 1070, 1071, 1072, 1073, 1074, 1075, 1076, 1077, 1078] | 522 | www.cancerimagingarchive.net |
| TCIA: CMB-AML [1079] | 3 | www.cancerimagingarchive.net |
| TCIA: CMB-CRC [1080] | 646 | www.cancerimagingarchive.net |
| TCIA: CMB-GEC [1081] | 8 | www.cancerimagingarchive.net |
| TCIA: CMB-LCA [1082] | 240 | www.cancerimagingarchive.net |
| TCIA: CMB-MEL [1083] | 234 | www.cancerimagingarchive.net |
| TCIA: CMB-MML [1084] | 109 | www.cancerimagingarchive.net |
| TCIA: CMB-PCA [1085] | 77 | www.cancerimagingarchive.net |
| TCIA: Colorectal-Liver-Metastases [1086, 1087] | 197 | www.cancerimagingarchive.net |
| TCIA: COVID-19-AR [1088, 1089, 1090] | 154 | www.cancerimagingarchive.net |
| TCIA: COVID-19-NY-SBU [1091] | 3124 | www.cancerimagingarchive.net |
| TCIA: CPTAC-CCRCC [1092, 1093, 1094, 1095] | 606 | www.cancerimagingarchive.net |
| TCIA: CPTAC-CM [1096, 1097] | 147 | www.cancerimagingarchive.net |
| TCIA: CPTAC-LSCC [1098, 1099] | 204 | www.cancerimagingarchive.net |
| TCIA: CPTAC-LUAD [1100, 1101, 1102] | 193 | www.cancerimagingarchive.net |
| TCIA: CPTAC-PDA [1103, 1104, 1105] | 923 | www.cancerimagingarchive.net |
| TCIA: CPTAC-SAR [1106] | 229 | www.cancerimagingarchive.net |
| TCIA: CPTAC-UCEC [1107, 1108, 1109, 1105] | 1661 | www.cancerimagingarchive.net |
| TCIA: CT COLONOGRAPHY [161, 1110] | 1745 | www.cancerimagingarchive.net |
| TCIA: CT Lymph Nodes [177, 1111, 178] | 176 | www.cancerimagingarchive.net |
| TCIA: CT-Phantom4Radiomics [1112, 1113] | 238 | www.cancerimagingarchive.net |
| TCIA: CT-vs-PET-Ventilation-Imaging [1114, 1115] | 79 | www.cancerimagingarchive.net |
| TCIA: CTpred-Sunitinib-panNET [1116, 1117] | 76 | www.cancerimagingarchive.net |
| TCIA: Duke-Breast-Cancer-MRI [220, 1118] | 5034 | www.cancerimagingarchive.net |
| TCIA: EA1141 [1119, 1120] | 8917 | www.cancerimagingarchive.net |
| TCIA: GLIS-RT [1121, 1122] | 690 | www.cancerimagingarchive.net |
| TCIA: HCC-TACE-Seg [1123, 1124] | 550 | www.cancerimagingarchive.net |
| TCIA: Head-Neck-Cetuximab [1125, 1126] | 1021 | www.cancerimagingarchive.net |
| TCIA: Head-Neck-PET-CT [1127, 1128] | 802 | www.cancerimagingarchive.net |
| TCIA: Healthy-Total-Body-CTs [1129, 167] | 135 | www.cancerimagingarchive.net |
| TCIA: HNC-IMRT-70-33 [1130] | 211 | www.cancerimagingarchive.net |
| TCIA: HNSCC [1131, 1132, 1133] | 2800 | www.cancerimagingarchive.net |
| TCIA: HNSCC-3DCT-RT [163, 1134] | 93 | www.cancerimagingarchive.net |
| TCIA: ICDC-Glioma [1135, 1136] | 587 | www.cancerimagingarchive.net |
| TCIA: ISPY1 [217, 1137] | 5019 | www.cancerimagingarchive.net |
| TCIA: ISPY2 [219, 1138] | 25636 | www.cancerimagingarchive.net |
| TCIA: LCTSC [1139, 1140] | 60 | www.cancerimagingarchive.net |
| TCIA: LGG-1p19qDeletion [1141, 1142, 1143] | 304 | www.cancerimagingarchive.net |
| TCIA: LIDC-IDRI [122, 1144, 123] | 1017 | www.cancerimagingarchive.net |
| TCIA: Lung Phantom [1145] | 1 | www.cancerimagingarchive.net |
| TCIA: Lung-Fused-CT-Pathology [1146, 1147] | 34 | www.cancerimagingarchive.net |
| TCIA: Lung-PET-CT-Dx [1148] | 884 | www.cancerimagingarchive.net |
| TCIA: LungCT-Diagnosis [1149, 1150] | 61 | www.cancerimagingarchive.net |
| TCIA: Meningioma-SEG-CLASS [1151, 1152] | 482 | www.cancerimagingarchive.net |
| TCIA: MIDRC-RICORD-1A [1153, 1154] | 211 | www.cancerimagingarchive.net |
| TCIA: MIDRC-RICORD-1B [1155, 1154] | 120 | www.cancerimagingarchive.net |
| TCIA: Mouse-Astrocytoma [1156] | 236 | www.cancerimagingarchive.net |
| TCIA: Mouse-Mammary [1157] | 205 | www.cancerimagingarchive.net |
| TCIA: MRI-DIR [1158, 1159] | 52 | www.cancerimagingarchive.net |
| TCIA: NaF Prostate [1160, 1161] | 214 | www.cancerimagingarchive.net |
| TCIA: NLST [1162, 1163] | 133245 | www.cancerimagingarchive.net |
| TCIA: NSCLC Radiogenomics [1164, 1165, 1166] | 1087 | www.cancerimagingarchive.net |
| TCIA: NSCLC-Radiomics [172, 1167] | 422 | www.cancerimagingarchive.net |
| TCIA: NSCLC-Radiomics-Genomics [1168, 1167] | 89 | www.cancerimagingarchive.net |
| TCIA: NSCLC-Radiomics-Interobserver1 [1169, 1170, 1167] | 22 | www.cancerimagingarchive.net |
| TCIA: OPC-Radiomics [1171, 1172] | 606 | www.cancerimagingarchive.net |
| TCIA: Pancreas-CT [108, 57] | 80 | www.cancerimagingarchive.net |
| TCIA: Pancreatic-CT-CBCT-SEG [1173, 1174] | 200 | www.cancerimagingarchive.net |
| TCIA: PDMR-292921-168-R [1175] | 71 | www.cancerimagingarchive.net |
| TCIA: PDMR-425362-245-T [1176] | 95 | www.cancerimagingarchive.net |
| TCIA: PDMR-521955-158-R4 [1177] | 122 | www.cancerimagingarchive.net |
| TCIA: PDMR-833975-119-R [1178] | 80 | www.cancerimagingarchive.net |
| TCIA: PDMR-997537-175-T [1179] | 52 | www.cancerimagingarchive.net |
| TCIA: PDMR-BL0293-F563 [1180, 1181] | 66 | www.cancerimagingarchive.net |
| TCIA: PDMR-Texture-Analysis [1182] | 514 | www.cancerimagingarchive.net |
| TCIA: Pediatric-CT-SEG [1183, 1184] | 358 | www.cancerimagingarchive.net |
| TCIA: Pelvic-Reference-Data [1185, 1186, 1187] | 116 | www.cancerimagingarchive.net |
| TCIA: Phantom FDA [1188, 1189] | 4431 | www.cancerimagingarchive.net |
| TCIA: Prostate Fused-MRI-Pathology [1190, 1191, 1192, 1193, 1194] | 228 | www.cancerimagingarchive.net |
| TCIA: Prostate-3T [231] | 64 | www.cancerimagingarchive.net |
| TCIA: Prostate-Anatomical-Edge-Cases [1195, 1196] | 131 | www.cancerimagingarchive.net |
| TCIA: PROSTATE-DIAGNOSIS [232] | 277 | www.cancerimagingarchive.net |
| TCIA: PROSTATE-MRI [1197] | 130 | www.cancerimagingarchive.net |
| TCIA: Prostate-MRI-US-Biopsy [1198, 1199, 1200, 1201, 1202, 1203, 1204, 1205, 1206, 1207, 1208, 1209, 1210] | 4819 | www.cancerimagingarchive.net |
| TCIA: PROSTATEx [1211, 1212] | 17965 | www.cancerimagingarchive.net |
| TCIA: Pseudo-PHI-DICOM-Data [1213, 1214] | 22 | www.cancerimagingarchive.net |
| TCIA: QIBA CT-1C [1215] | 211 | www.cancerimagingarchive.net |
| TCIA: QIN Breast DCE-MRI [1216, 1217] | 632 | www.cancerimagingarchive.net |
| TCIA: QIN GBM Treatment Response [1218, 1219, 1220] | 1614 | www.cancerimagingarchive.net |
| TCIA: QIN LUNG CT [1221] | 47 | www.cancerimagingarchive.net |
| TCIA: QIN-BRAIN-DSC-MRI [1222, 1223] | 270 | www.cancerimagingarchive.net |
| TCIA: QIN-BREAST [1224] | 220 | www.cancerimagingarchive.net |
| TCIA: QIN-PROSTATE-Repeatability [1225, 1226, 1227, 1228, 1229] | 90 | www.cancerimagingarchive.net |
| TCIA: QIN-SARCOMA [1230, 1231] | 2168 | www.cancerimagingarchive.net |
| TCIA: RADCURE [1232, 1233] | 3342 | www.cancerimagingarchive.net |
| TCIA: ReMIND [1234, 1235] | 986 | www.cancerimagingarchive.net |
| TCIA: RIDER Breast MRI [1236] | 40 | www.cancerimagingarchive.net |
| TCIA: RIDER Lung CT [1030, 1237] | 63 | www.cancerimagingarchive.net |
| TCIA: RIDER Lung PET-CT [1238] | 984 | www.cancerimagingarchive.net |
| TCIA: RIDER Pilot [1239] | 130 | www.cancerimagingarchive.net |
| TCIA: RPA-Head-and-Neck-Lymph-Nodes [1240, 1241] | 46 | www.cancerimagingarchive.net |
| TCIA: Soft-tissue-Sarcoma [1242, 1243] | 306 | www.cancerimagingarchive.net |
| TCIA: SPIE-AAPM Lung CT Challenge [1244, 1245, 1246] | 70 | www.cancerimagingarchive.net |
| TCIA: StageII-Colorectal-CT [1247, 1248] | 230 | www.cancerimagingarchive.net |
| TCIA: TCGA-BLCA [1249] | 767 | www.cancerimagingarchive.net |
| TCIA: TCGA-BRCA [1250] | 1350 | www.cancerimagingarchive.net |
| TCIA: TCGA-CESC [1251] | 447 | www.cancerimagingarchive.net |
| TCIA: TCGA-COAD [1252] | 55 | www.cancerimagingarchive.net |
| TCIA: TCGA-ESCA [1253] | 105 | www.cancerimagingarchive.net |
| TCIA: TCGA-KICH [1254] | 88 | www.cancerimagingarchive.net |
| TCIA: TCGA-KIRC [1255] | 2015 | www.cancerimagingarchive.net |
| TCIA: TCGA-KIRP [1256] | 301 | www.cancerimagingarchive.net |
| TCIA: TCGA-LIHC [208] | 1265 | www.cancerimagingarchive.net |
| TCIA: TCGA-LUAD [1257] | 397 | www.cancerimagingarchive.net |
| TCIA: TCGA-LUSC [1258] | 200 | www.cancerimagingarchive.net |
| TCIA: TCGA-OV [1259] | 633 | www.cancerimagingarchive.net |
| TCIA: TCGA-PRAD [1260] | 163 | www.cancerimagingarchive.net |
| TCIA: TCGA-READ [1261] | 28 | www.cancerimagingarchive.net |
| TCIA: TCGA-SARC [1262] | 26 | www.cancerimagingarchive.net |
| TCIA: TCGA-STAD [1263] | 252 | www.cancerimagingarchive.net |
| TCIA: TCGA-THCA [1264] | 22 | www.cancerimagingarchive.net |
| TCIA: TCGA-UCEC [1265] | 641 | www.cancerimagingarchive.net |
| TCIA: UPENN-GBM [1266, 1267] | 2610 | www.cancerimagingarchive.net |
| TCIA: Vestibular-Schwannoma-MC-RC [1268, 1269] | 354 | www.cancerimagingarchive.net |
| TCIA: Vestibular-Schwannoma-SEG [153, 1270] | 484 | www.cancerimagingarchive.net |
| TDSC-ABUS 2023 [1271] | 200 | tdsc-abus2023.grand-challenge.org |
| ToothFairy2 [1272, 1273, 1274] | 480 | ditto.ing.unimore.it |
| ToothFairy3 [1275, 1272, 1273, 1274] | 532 | ditto.ing.unimore.it |
| TopBrain 2025 [1276, 1277] | 50 | zenodo.org |
| TopCoW 2024 [1277] | 250 | zenodo.org |
| TotalSegmentator MRI v2 [1278] | 616 | zenodo.org |
| TotalSegmentator v2 [32] | 1228 | zenodo.org |
| TrackRAD2025 [1279] | 50 | trackrad2025.grand-challenge.org |
| TriALS [1280] | 240 | www.synapse.org |
| UCSF-PDGM [1281] | 3952 | www.cancerimagingarchive.net |
| ULS23 [45, 1282, 171] | 1560 | zenodo.org |
| UMD [1283] | 300 | figshare.com |
| UPENN-GBM (preprocessed NIfTI part) [1266] | 588 | www.cancerimagingarchive.net |
| VALDO 2021 Task 2 [1284, 1285, 1286, 1287, 1288] | 72 | zenodo.org |
| VerSe 2019 [1289, 1290, 1291] | 160 | github.com |
| VerSe 2020 [1289, 1290, 1291, 1292] | 214 | github.com |
| WMH Segmentation Challenge [1293, 1294] | 320 | doi.org |
| WORD [1295, 1296] | 120 | github.com |
