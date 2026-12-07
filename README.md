# Everything is Tokens Benchmark

> **Trial branch.** Its documents are 212 of November 2026's 616: those from EFF, government, courts, parliaments and fiction wikis, the sources where a blind read found almost no AI writing (4 of the 212 scored 50 or more in 100). It has no code, math, science or non-English text. `main` has all 13 domains.

Simple, effective benchmark for local LLMs, runable on a single workstation or a high-memory laptop.

Scores range 0-1. Higher = more intelligent, across many domains.

<!-- results:start -->
|   Rank | Model                                  |   Score |   Cost per 1,000 documents |
|-------:|:---------------------------------------|--------:|---------------------------:|
|      1 | gemma-4-31b                            |   0.813 |                      $2.10 |
|    2–3 | gemma-4-26b-a4b                        |   0.806 |                      $0.77 |
|    2–3 | mistral-small-3.1-24b-base             |   0.806 |                      $1.42 |
|    4–5 | muse-glimmer-30b (chat)                |   0.805 |                      $1.91 |
|    4–5 | gemma-3-27b                            |   0.805 |                      $2.26 |
|    6–7 | marin-32b-base                         |   0.803 |                      $1.89 |
|    6–7 | nemotron-3.5-super-vl-120b-a12b (chat) |   0.802 |                      $1.67 |
|      8 | mistral-nemo-12b-base                  |   0.801 |                      $0.90 |
|   9–10 | qwen2.5-32b                            |   0.800 |                      $2.23 |
|   9–10 | falcon-h1-34b-base                     |   0.800 |                      $2.98 |
|  11–12 | olmo-3-32b                             |   0.800 |                      $1.97 |
|  11–16 | nanbeige4.3-33b-base                   |   0.799 |                      $2.00 |
|  12–15 | seed-oss-36b-base                      |   0.799 |                      $2.74 |
|  12–16 | kimi-linear-48b-a3b-base               |   0.799 |                      $0.92 |
|  12–18 | joyai-llm-flash-base                   |   0.799 |                      $0.91 |
|  13–17 | gemma-3-12b                            |   0.799 |                      $1.21 |
|  15–19 | nemotron-3-nano-30b-a3b-base           |   0.798 |                      $0.97 |
|  17–20 | nemotron-3.5-lightning-30b-a3b-base    |   0.798 |                      $0.91 |
|  17–20 | glm-4.6v (chat)                        |   0.798 |                      $1.26 |
|  17–20 | ministral-3-14b-base                   |   0.798 |                      $0.99 |
|  21–23 | k2-horizon-32b-base                    |   0.797 |                      $2.29 |
|  21–23 | qwen2.5-14b                            |   0.797 |                      $1.06 |
|  21–23 | qwen3.5-35b-a3b-base                   |   0.797 |                      $1.04 |
|  24–26 | granite-4.1-30b-base                   |   0.795 |                      $1.69 |
|  24–30 | nemotron-3-super-120b-a12b (chat)      |   0.794 |                      $1.69 |
|  24–30 | qwen3.5-122b-a10b (chat)               |   0.794 |                      $1.39 |
|  25–30 | qwen3-30b-a3b-base                     |   0.794 |                      $0.90 |
|  26–30 | qwen3.8-27b (chat)                     |   0.794 |                      $1.75 |
|  26–30 | gemma-4-e4b                            |   0.794 |                      $0.85 |
|  24–31 | mistral-small-4-119b (chat)            |   0.793 |                      $1.13 |
|  30–31 | qwen3-next-80b-a3b (chat)              |   0.791 |                      $1.48 |
|  32–33 | ling-2.6-flash-base                    |   0.791 |                      $1.51 |
|  32–33 | nemotron-labs-3-puzzle-75b-a9b (chat)  |   0.790 |                      $1.43 |
|  34–35 | glm-4.5-air (chat)                     |   0.787 |                      $1.22 |
|  34–36 | qwen3-14b-base                         |   0.786 |                      $1.03 |
|  35–36 | apertus-8b                             |   0.786 |                      $0.94 |
|     37 | qwen3.5-9b-base                        |   0.785 |                      $0.70 |
|  38–39 | ministral-3-3b-base                    |   0.781 |                      $0.59 |
|  38–39 | gemma-4-e2b                            |   0.781 |                      $0.54 |
|  40–42 | smollm3-3b-base                        |   0.777 |                      $0.51 |
|  40–42 | qwen3-coder-next-80b-a3b (chat)        |   0.777 |                      $1.57 |
|  41–43 | lfm2.5-24b-a2b-base                    |   0.776 |                      $0.69 |
|  41–43 | qwen3.5-4b-base                        |   0.776 |                      $0.76 |
|  44–45 | ling-3.0-tiny-base                     |   0.769 |                      $0.98 |
|  44–45 | glm-4.7-flash (chat)                   |   0.769 |                      $1.04 |
|  46–47 | granite-4.0-h-micro-base               |   0.765 |                      $0.51 |
|  46–48 | minicpm5-2b-base                       |   0.764 |                      $0.40 |
|  48–49 | laguna-s-2.1 (chat)                    |   0.761 |                      $1.43 |
|  47–52 | qwen3-235b-a22b (chat)                 |   0.760 |                      $2.58 |
|  49–51 | granite-4.0-h-1b-base                  |   0.758 |                      $0.34 |
|  49–52 | gpt-oss-120b (chat)                    |   0.757 |                      $1.04 |
|  50–52 | qwen3.5-2b-base                        |   0.757 |                      $0.42 |
|  53–54 | minicpm5-1b-base                       |   0.749 |                      $0.21 |
|  53–54 | lfm3-1.7b-base                         |   0.748 |                      $0.32 |
|     55 | ternary-bonsai-8b (chat)               |   0.746 |                      $1.14 |
|  56–58 | longcat-flash-lite (chat)              |   0.736 |                      $1.05 |
|  56–57 | qwen3.5-0.8b-base                      |   0.734 |                      $0.28 |
|  57–58 | ternary-bonsai-4b (chat)               |   0.731 |                      $0.70 |
|     59 | bonsai-8b (chat)                       |   0.726 |                      $1.11 |
|     60 | bonsai-4b (chat)                       |   0.717 |                      $0.68 |
|     61 | granite-4.0-h-350m-base                |   0.715 |                      $0.19 |
|     62 | kolibri-1 (chat)                       |   0.689 |                      $1.45 |
|     63 | lfm3-vl-2b (chat)                      |   0.640 |                      $0.31 |
|     64 | gpt-oss-20b (chat)                     |   0.512 |                      $0.83 |
<!-- results:end -->

![Score against cost per 1,000 documents, with the Pareto frontier](docs/charts/all.svg)

[Scores by domain](https://zachmayer.github.io/everything-is-tokens/)

## Details

LLMs are fundamentally next-token predictors. This is their core skill, and it is remarkably powerful. All of an LLM's capabilities come from its ability to put together long sequences of tokens. String together the right sequence of tokens, and you can prove the Riemann hypothesis (which is, itself, a sequence of perplexing tokens).

That suggests a simple, effective benchmark for open-weight LLMs: give a model out-of-sample text, have it predict each token, and score its predicted probabilities against the actual tokens with cross-entropy.

The easiest way to get out-of-sample texts is to collect them [in the future](https://xkcd.com/209/), after the models have been trained and released. I tested a set of models from October 2026 or before on documents first published in November 2026. 

## Loss

Cross-entropy is the same thing as logloss, which is the same thing as log perplexity, which is the same thing as negative log-likelihood. I had heard these terms in various contexts for almost a decade before I realized they all measure the *same thing*. Nats and bits are its units, the way meters and feet both measure length: nats use the natural log, bits use log base 2, and 1 nat is 1.44 bits. I measure in nats.

[Perplexity](https://openai.com/index/perplexity-and-intelligence/) is the main measure AI labs target in pretraining, in the sense that it is exactly what they minimize when they run a large backpropagation run. Most labs believe that lower pretraining perplexity is what enables reinforcement learning (RL) fine-tuning for things like "conversational assistant", "AI coding agent" or "paperclip maximizer".

In short, pretraining is all about minimizing perplexity, which is what I measure here.

## ML

I take the model's output probabilities from its softmax layer, compare them to the actual next token in the document (starting with the document's title), and compute the [cross-entropy](https://en.wikipedia.org/wiki/Cross-entropy). Each model uses its own tokenizer, so different models break the document up into different pieces.

I then sum the cross-entropy over the document and divide by the document's bytes, to get the average cross-entropy per byte for the document. This number is comparable across models.

Cross-entropy ranges from 0 (a perfect model) to infinity, and I've never found that range intuitive. So I normalize by the cross-entropy of a baseline model: the distribution of tokens in English (from Wikipedia, in OpenAI's `cl100k_base` tokens), with unknown tokens given a very small probability. The score is 1 − mean(model cross-entropy) / mean(baseline cross-entropy) over all the documents. 0 is the same as randomly guessing likely English tokens, and 1 is a perfect model.

## Compute
I run the experiments on [Modal](https://modal.com), limiting them to models that fit on a single GPU. Cost is the GPU time to load a model and score 1,000 documents, at Modal's list prices. Most of these models would run on a workstation/laptop with sufficient GPU RAM.

## Run it yourself

Requirements:

- Linux with an NVIDIA GPU, or a Mac with Apple silicon
- A [Modal](modal/README.md) account, for `make modal-one` and `make all`

```sh
make help       # every target
make install    # pdftotext, uv, the Python packages and vLLM
make one        # one document, one small model, on this machine (make one MODEL=ministral-3-14b-base for another)
make modal-one  # the same on Modal
make all        # everything, on Modal
```

- [Method details](METHOD_DETAILS.md)
- [Inputs](inputs/README.md)
- [Outputs](outputs/README.md)

## References

- [Uncheatable Eval](https://github.com/Jellyfish042/uncheatable_eval)
- [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/), Jakub Pachocki, OpenAI, 2026
- [Cross-entropy](https://en.wikipedia.org/wiki/Cross-entropy), Wikipedia
