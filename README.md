# Zach Bench

How well open models predict text written after they were trained.

![Score against cost per 1,000 documents, with the Pareto frontier](outputs/results/cost_vs_score.svg)

<!-- results:start -->
646 documents first published in 2026-11.

| Rank | Model | Base | Score | Cost per 1,000 documents |
| ---: | --- | :---: | ---: | ---: |
| 1 | gemma-4-31b | ✓ | 0.853 | $2.39 |
| 2 | muse-glimmer-30b | chat | 0.849 | $2.16 |
| 3 | gemma-4-26b-a4b | ✓ | 0.846 | $0.90 |
| 4 | falcon-h1-34b-base | ✓ | 0.844 | $3.36 |
| 5 | qwen3.5-35b-a3b-base | ✓ | 0.843 | $1.25 |
| 6 | qwen3.8-27b | chat | 0.843 | $2.05 |
| 7 | ministral-3-14b-base | ✓ | 0.842 | $1.10 |
| 8 | seed-oss-36b-base | ✓ | 0.842 | $3.08 |
| 9 | nemotron-3.5-lightning-30b-a3b-base | ✓ | 0.841 | $1.09 |
| 10 | kimi-linear-48b-a3b-base | ✓ | 0.841 | $1.12 |
| 11 | marin-32b-base | ✓ | 0.840 | $2.29 |
| 12 | olmo-3-32b | ✓ | 0.839 | $2.34 |
| 13 | granite-4.1-30b-base | ✓ | 0.839 | $2.08 |
| 14 | apertus-8b | ✓ | 0.827 | $1.03 |
| 15 | lfm2.5-24b-a2b-base | ✓ | 0.824 | $0.78 |
| 16 | gpt-oss-120b | chat | 0.822 | $1.25 |
| 17 | ling-3.0-tiny-base | ✓ | 0.821 | $1.13 |
| 18 | glm-4.7-flash | chat | 0.818 | $1.17 |
<!-- results:end -->

- **Score:** per document, 1 − model loss ÷ baseline loss, averaged over documents: 0 = English token frequencies, 1 = perfect. A model's loss is its cross-entropy summed over the whole document, divided by the document's bytes. The baseline predicts each token from its frequency in English.
- **Cost:** GPU time at Modal list prices. Every model runs in bfloat16 on one GPU.

[Scores by domain](https://claude.ai/artifact/GDMTPQV8o1sdswY6u8XZ3B) · [Method](docs/method.md) · [Documents](docs/documents.md) · `make help`
