# Zach Bench

How well open models predict text written after they were trained.

![Score against cost per 1,000 documents, with the Pareto frontier](outputs/results/cost_vs_score.svg)

<!-- results:start -->
646 documents first published in 2026-11.

| Rank | Model | Base | Score | Cost per 1,000 documents |
| ---: | --- | :---: | ---: | ---: |
| 1 | gemma-4-31b | ✓ | 0.871 | $2.39 |
| 2 | muse-glimmer-30b | chat | 0.868 | $2.16 |
| 3 | gemma-4-26b-a4b | ✓ | 0.865 | $0.90 |
| 4 | falcon-h1-34b-base | ✓ | 0.864 | $3.36 |
| 5 | qwen3.8-27b | chat | 0.863 | $2.05 |
| 6 | qwen3.5-35b-a3b-base | ✓ | 0.863 | $1.25 |
| 7 | ministral-3-14b-base | ✓ | 0.862 | $1.10 |
| 8 | seed-oss-36b-base | ✓ | 0.862 | $3.08 |
| 9 | nemotron-3.5-lightning-30b-a3b-base | ✓ | 0.861 | $1.09 |
| 10 | kimi-linear-48b-a3b-base | ✓ | 0.861 | $1.12 |
| 11 | granite-4.1-30b-base | ✓ | 0.859 | $2.08 |
| 12 | marin-32b-base | ✓ | 0.858 | $2.29 |
| 13 | olmo-3-32b | ✓ | 0.857 | $2.34 |
| 14 | apertus-8b | ✓ | 0.847 | $1.03 |
| 15 | gpt-oss-120b | chat | 0.845 | $1.25 |
| 16 | lfm2.5-24b-a2b-base | ✓ | 0.845 | $0.78 |
| 17 | ling-3.0-tiny-base | ✓ | 0.843 | $1.13 |
| 18 | glm-4.7-flash | chat | 0.840 | $1.17 |
<!-- results:end -->

- **Score:** 1 − model loss ÷ baseline loss: 0 = English token frequencies, 1 = perfect. A loss is the mean, over documents, of each document's cross-entropy per byte: the loss summed over the whole document, divided by its bytes. The baseline predicts each token from its frequency in English.
- **Cost:** GPU time at Modal list prices. Every model runs in bfloat16 on one GPU.

[Scores by domain](outputs/results/domains.svg) · [Method](docs/method.md) · [Documents](docs/documents.md) · `make help`
