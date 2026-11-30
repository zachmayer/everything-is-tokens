# blackbox-bpb

How well open models predict text written after they were trained: cross-entropy on about 650 full-length documents first published each month, in 13 domains. Every model runs in bfloat16 on one GPU.

## Results

<!-- results:start -->
Mean over 646 documents, each weighted equally.

| Rank | Model | Log loss (nats per byte) | Cost of a monthly run |
| ---: | --- | ---: | ---: |
| 1 | gemma-4-31b | 0.338 | $1.52 |
| 2 | qwen3.8-27b | 0.359 | $1.27 |
| 3 | nemotron-3-nano-30b-base | 0.365 | $0.57 |
| 4 | marin-32b-base | 0.373 | $1.42 |
| 5 | olmo-3-32b | 0.376 | $1.49 |
<!-- results:end -->

![Cross-entropy against cost per document, with the Pareto frontier](outputs/results/cost_vs_cross_entropy.svg)

- **Cross-entropy:** each document's average cross-entropy per byte: a model's surprisal (natural log) summed over its own tokens of the document, divided by the document's UTF-8 bytes, so models with different tokenizers compare. Lower is better. A model's score is the mean over documents, each counted once whatever its length.
- **Cost per document:** GPU time for one model load plus every document, at Modal list prices, divided by the number of documents.
- **More:** [how it works](docs/method.md), [the documents](docs/documents.md), and `make help` for the commands.
