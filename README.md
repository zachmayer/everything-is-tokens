# Everything is Tokens Benchmark

Simple, effective benchmark for local LLMs, runable on a single workstation or a high-memory laptop.

Scores range 0-1. Higher = more intelligent, across many domains.

<!-- results:start -->
|   Rank | Model                                  |   Score |   Cost per 1,000 documents |
|-------:|:---------------------------------------|--------:|---------------------------:|
|      1 | gemma-4-31b                            |   0.871 |                      $2.38 |
|      2 | muse-glimmer-30b (chat)                |   0.868 |                      $2.14 |
|    3–4 | nemotron-3.5-super-vl-120b-a12b (chat) |   0.867 |                      $1.81 |
|    3–4 | mistral-small-3.1-24b-base             |   0.867 |                      $1.56 |
|    5–6 | gemma-4-26b-a4b                        |   0.865 |                      $0.89 |
|    5–7 | nanbeige4.3-33b-base                   |   0.865 |                      $2.21 |
|    6–7 | gemma-3-27b                            |   0.865 |                      $2.51 |
|      8 | falcon-h1-34b-base                     |   0.864 |                      $3.28 |
|   9–11 | qwen3.5-35b-a3b-base                   |   0.863 |                      $1.18 |
|   9–11 | glm-4.6v (chat)                        |   0.863 |                      $1.47 |
|   9–11 | qwen3.8-27b (chat)                     |   0.863 |                      $1.99 |
|  12–13 | ministral-3-14b-base                   |   0.862 |                      $1.08 |
|  12–15 | joyai-llm-flash-base                   |   0.862 |                      $0.99 |
|  13–15 | qwen2.5-32b                            |   0.862 |                      $2.60 |
|  14–16 | seed-oss-36b-base                      |   0.861 |                      $3.06 |
|  14–16 | mistral-nemo-12b-base                  |   0.861 |                      $0.97 |
|  17–18 | nemotron-3.5-lightning-30b-a3b-base    |   0.861 |                      $1.00 |
|  17–19 | nemotron-3-nano-30b-a3b-base           |   0.861 |                      $0.94 |
|  17–21 | kimi-linear-48b-a3b-base               |   0.861 |                      $1.02 |
|  19–21 | k2-horizon-32b-base                    |   0.860 |                      $2.58 |
|  19–24 | mistral-small-4-119b (chat)            |   0.860 |                      $1.22 |
|  21–24 | qwen3.5-122b-a10b (chat)               |   0.860 |                      $1.62 |
|  21–24 | gemma-3-12b                            |   0.860 |                      $1.34 |
|  21–24 | nemotron-3-super-120b-a12b (chat)      |   0.860 |                      $1.79 |
|  25–27 | qwen2.5-14b                            |   0.858 |                      $1.21 |
|  25–27 | granite-4.1-30b-base                   |   0.858 |                      $2.02 |
|  26–28 | qwen3-30b-a3b-base                     |   0.858 |                      $1.02 |
|  27–29 | ling-2.6-flash-base                    |   0.858 |                      $1.68 |
|  27–29 | marin-32b-base                         |   0.858 |                      $2.24 |
|  30–31 | olmo-3-32b                             |   0.857 |                      $2.34 |
|  30–32 | qwen3-next-80b-a3b (chat)              |   0.857 |                      $1.70 |
|  31–32 | nemotron-labs-3-puzzle-75b-a9b (chat)  |   0.856 |                      $1.52 |
|  33–34 | glm-4.5-air (chat)                     |   0.854 |                      $1.44 |
|  33–35 | gemma-4-e4b                            |   0.854 |                      $0.95 |
|  34–35 | qwen3.5-9b-base                        |   0.854 |                      $0.79 |
|     36 | qwen3-14b-base                         |   0.852 |                      $1.17 |
|     37 | ministral-3-3b-base                    |   0.848 |                      $0.64 |
|  38–40 | apertus-8b                             |   0.847 |                      $1.00 |
|  38–40 | qwen3.5-4b-base                        |   0.847 |                      $0.88 |
|  38–40 | qwen3-coder-next-80b-a3b (chat)        |   0.847 |                      $1.77 |
|  41–42 | lfm2.5-24b-a2b-base                    |   0.845 |                      $0.75 |
|  41–42 | gpt-oss-120b (chat)                    |   0.845 |                      $1.24 |
|  43–44 | ling-3.0-tiny-base                     |   0.843 |                      $1.06 |
|  43–44 | gemma-4-e2b                            |   0.842 |                      $0.60 |
|  45–46 | glm-4.7-flash (chat)                   |   0.840 |                      $1.14 |
|  45–46 | smollm3-3b-base                        |   0.840 |                      $0.61 |
|     47 | laguna-s-2.1 (chat)                    |   0.837 |                      $1.54 |
|     48 | minicpm5-2b-base                       |   0.835 |                      $0.44 |
|     49 | qwen3.5-2b-base                        |   0.831 |                      $0.47 |
|     50 | granite-4.0-h-micro-base               |   0.830 |                      $0.61 |
|  51–53 | granite-4.0-h-1b-base                  |   0.826 |                      $0.40 |
|  51–53 | lfm3-1.7b-base                         |   0.826 |                      $0.36 |
|  51–53 | qwen3-235b-a22b (chat)                 |   0.824 |                      $2.99 |
|     54 | ternary-bonsai-8b (chat)               |   0.820 |                      $1.33 |
|  55–56 | minicpm5-1b-base                       |   0.818 |                      $0.24 |
|  55–56 | longcat-flash-lite (chat)              |   0.817 |                      $1.10 |
|     57 | qwen3.5-0.8b-base                      |   0.814 |                      $0.32 |
|     58 | ternary-bonsai-4b (chat)               |   0.808 |                      $0.81 |
|     59 | bonsai-8b (chat)                       |   0.801 |                      $1.29 |
|     60 | bonsai-4b (chat)                       |   0.794 |                      $0.80 |
|     61 | granite-4.0-h-350m-base                |   0.789 |                      $0.21 |
|     62 | kolibri-1 (chat)                       |   0.781 |                      $1.54 |
|     63 | lfm3-vl-2b (chat)                      |   0.738 |                      $0.34 |
|     64 | gpt-oss-20b (chat)                     |   0.713 |                      $0.96 |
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
