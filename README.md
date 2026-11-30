# blackbox-bpb

How well open models predict text written after they were trained: log loss on about 650 full-length documents first published each month, in 13 domains. Every model runs at native precision on one GPU.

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

![Log loss against the cost of a monthly run, with the Pareto frontier](results/cost_vs_log_loss.svg)

- **Log loss** (cross-entropy), in nats per byte: a model's surprisal summed over every token of a document, divided by the document's UTF-8 bytes, so models with different tokenizers compare. Lower is better. Each document counts once, whatever its length.
- **Cost:** GPU time for one model load plus every document, at Modal list prices.
- **More:** [how it works](docs/method.md), [the documents](docs/documents.md), and `make help` for the commands.
