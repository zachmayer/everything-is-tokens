# Zach Bench

How well open models predict text written after they were trained.

![Score against cost per document, with the Pareto frontier](outputs/results/cost_vs_score.svg)

<!-- results:start -->
646 documents first published in 2026-11.

| Rank | Model | Base | Score | Cross-entropy per byte | Cost per document |
| ---: | --- | :---: | ---: | ---: | ---: |
| 1 | gemma-4-31b | ✓ | 0.853 | 0.338 | 0.24¢ |
| 2 | muse-glimmer-30b | chat | 0.849 | 0.346 | 0.22¢ |
| 3 | gemma-4-26b-a4b | ✓ | 0.846 | 0.353 | 0.09¢ |
| 4 | falcon-h1-34b-base | ✓ | 0.844 | 0.356 | 0.34¢ |
| 5 | qwen3.5-35b-a3b-base | ✓ | 0.843 | 0.359 | 0.13¢ |
| 6 | qwen3.8-27b | chat | 0.843 | 0.359 | 0.20¢ |
| 7 | ministral-3-14b-base | ✓ | 0.842 | 0.361 | 0.11¢ |
| 8 | seed-oss-36b-base | ✓ | 0.842 | 0.363 | 0.31¢ |
| 9 | nemotron-3.5-lightning-30b-a3b-base | ✓ | 0.841 | 0.365 | 0.11¢ |
| 10 | marin-32b-base | ✓ | 0.840 | 0.373 | 0.23¢ |
| 11 | olmo-3-32b | ✓ | 0.839 | 0.376 | 0.23¢ |
| 12 | granite-4.1-30b-base | ✓ | 0.839 | 0.371 | 0.21¢ |
| 13 | apertus-8b | ✓ | 0.827 | 0.401 | 0.10¢ |
| 14 | lfm2.5-24b-a2b-base | ✓ | 0.824 | 0.407 | 0.08¢ |
| 15 | gpt-oss-120b | chat | 0.822 | 0.406 | 0.12¢ |
| 16 | ling-3.0-tiny-base | ✓ | 0.821 | 0.413 | 0.11¢ |
| 17 | glm-4.7-flash | chat | 0.818 | 0.420 | 0.12¢ |
<!-- results:end -->

- **Score:** per document, 1 − the model's cross-entropy ÷ a baseline's that predicts each token from its English frequency; averaged over documents. 0 = English token frequencies, 1 = perfect.
- **Cross-entropy per byte:** the model's surprisal summed over the whole document, divided by its UTF-8 bytes.
- **Cost:** GPU time per document at Modal list prices. Each model runs in bfloat16 on one GPU.

[Scores by domain](outputs/results/domains.md) · [Method](docs/method.md) · [Documents](docs/documents.md) · `make help`
