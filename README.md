# blackbox-bpb

How well open models predict text written after they were trained: log loss on about 650 full-length documents first published each month, in 13 domains. Every model runs at native precision on one GPU.

## Results

<!-- results:start -->
| Rank | Model | Nats per byte | Documents | Cost of a full run |
| ---: | --- | ---: | ---: | ---: |
| 1 | gemma-4-31b | 0.338 | 646 | $1.52 |
| 2 | qwen3.8-27b | 0.359 | 646 | $1.27 |
| 3 | nemotron-3-nano-30b-base | 0.365 | 646 | $0.57 |
| 4 | marin-32b-base | 0.373 | 646 | $1.42 |
| 5 | olmo-3-32b | 0.376 | 646 | $1.49 |
<!-- results:end -->

![Log loss against the cost of a monthly run, with the Pareto frontier](results/cost_vs_log_loss.svg)

- **Log loss** (cross-entropy), in nats per byte: a model's surprisal summed over every token of a document, divided by the document's UTF-8 bytes. Lower is better, and the tokenizer doesn't matter. Each document counts once, whatever its length.
- **Cost:** GPU time for one model load plus every document, at Modal list prices.
- **More:** [how it works](docs/method.md), [the documents](docs/documents.md), and `make help` for the commands.
