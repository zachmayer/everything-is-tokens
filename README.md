# Everything is Tokens Benchmark

Simple, effective benchmark for local LLMs, runnable on a single workstation or a high-memory laptop.

A perfect model scores 1, and the [baseline](METHOD_DETAILS.md#score) scores 0. Higher = more intelligent.

<!-- results:start -->
|   Rank | Model                                  |   Score |   Size (GB) |   Cost per 1,000 documents | Precision   | Mixture of experts   |
|-------:|:---------------------------------------|--------:|------------:|---------------------------:|:------------|:---------------------|
|      1 | gemma-4-31b                            |   0.768 |        62.5 |                      $4.32 | bfloat16    | No                   |
|      2 | mistral-small-3.1-24b-base             |   0.763 |        48.0 |                      $2.47 | bfloat16    | No                   |
|      3 | olmo-3-32b                             |   0.761 |        64.5 |                      $3.46 | bfloat16    | No                   |
|      4 | nanbeige4.3-33b-base                   |   0.761 |        66.2 |                      $3.84 | bfloat16    | No                   |
|      5 | muse-glimmer-30b (chat)                |   0.760 |        59.6 |                      $3.21 | bfloat16    | No                   |
|      6 | gemma-3-27b                            |   0.760 |        54.9 |                      $4.11 | bfloat16    | No                   |
|      7 | nemotron-3.5-super-vl-120b-a12b (chat) |   0.759 |        75.0 |                      $2.99 | NVFP4       | Yes                  |
|      8 | marin-32b-base                         |   0.758 |        65.1 |                      $3.30 | bfloat16    | No                   |
|      9 | granite-4.1-30b-base                   |   0.758 |        57.7 |                      $2.94 | bfloat16    | No                   |
|     10 | gemma-4-26b-a4b                        |   0.758 |        51.6 |                      $2.02 | bfloat16    | Yes                  |
|     11 | k2-horizon-32b-base                    |   0.758 |        69.6 |                      $4.03 | bfloat16    | No                   |
|     12 | kimi-linear-48b-a3b-base               |   0.758 |        98.2 |                      $1.80 | bfloat16    | Yes                  |
|     13 | falcon-h1-34b-base                     |   0.758 |        67.3 |                      $5.25 | bfloat16    | No                   |
|     14 | seed-oss-36b-base                      |   0.756 |        72.3 |                      $4.97 | bfloat16    | No                   |
|     15 | nemotron-3-nano-30b-a3b-base           |   0.756 |        63.2 |                      $1.51 | bfloat16    | Yes                  |
|     16 | glm-4.6v (chat)                        |   0.756 |       110.0 |                      $2.47 | FP8         | Yes                  |
|     17 | nemotron-3.5-lightning-30b-a3b-base    |   0.755 |        65.8 |                      $1.30 | bfloat16    | Yes                  |
|     18 | qwen3.8-27b (chat)                     |   0.755 |        55.6 |                      $2.99 | bfloat16    | No                   |
|     19 | mistral-nemo-12b-base                  |   0.755 |        24.5 |                      $1.46 | bfloat16    | No                   |
|     20 | qwen2.5-32b                            |   0.755 |        65.5 |                      $4.24 | bfloat16    | No                   |
|     21 | ministral-3-14b-base                   |   0.754 |        27.9 |                      $1.57 | bfloat16    | No                   |
|     22 | nemotron-3-super-120b-a12b (chat)      |   0.754 |       128.4 |                      $2.75 | FP8         | Yes                  |
|     23 | gemma-3-12b                            |   0.753 |        24.4 |                      $2.27 | bfloat16    | No                   |
|     24 | qwen3.5-122b-a10b (chat)               |   0.753 |       127.2 |                      $2.16 | FP8         | Yes                  |
|     25 | inkling-2-mini (chat)                  |   0.752 |        20.2 |                      $1.85 | NVFP4       | Yes                  |
|     26 | qwen3.5-35b-a3b-base                   |   0.752 |        71.9 |                      $1.47 | bfloat16    | Yes                  |
|     27 | qwen2.5-14b                            |   0.751 |        29.5 |                      $1.92 | bfloat16    | No                   |
|     28 | joyai-llm-flash-base                   |   0.751 |        98.6 |                      $1.48 | bfloat16    | Yes                  |
|     29 | ling-2.6-flash-base                    |   0.751 |       108.8 |                      $2.94 | FP8         | Yes                  |
|     30 | qwen3-14b-base                         |   0.750 |        29.5 |                      $1.74 | bfloat16    | No                   |
|     31 | glm-4.5-air (chat)                     |   0.750 |       112.6 |                      $2.44 | FP8         | Yes                  |
|     32 | qwen3-30b-a3b-base                     |   0.749 |        61.1 |                      $1.17 | bfloat16    | Yes                  |
|     33 | nemotron-labs-3-puzzle-75b-a9b (chat)  |   0.749 |        83.0 |                      $2.72 | FP8         | Yes                  |
|     34 | mistral-small-4-119b (chat)            |   0.749 |       120.9 |                      $1.68 | FP8         | Yes                  |
|     35 | qwen3-235b-a22b (chat)                 |   0.748 |       124.5 |                      $4.57 | GPTQ 4-bit  | Yes                  |
|     36 | gemma-4-e4b                            |   0.746 |        16.0 |                      $1.51 | bfloat16    | No                   |
|     37 | qwen3-next-80b-a3b (chat)              |   0.746 |        82.1 |                      $2.41 | FP8         | Yes                  |
|     38 | minicpm5-15b-a2.5b-base                |   0.746 |        30.0 |                      $1.50 | bfloat16    | Yes                  |
|     39 | qwen3.5-9b-base                        |   0.745 |        19.3 |                      $1.26 | bfloat16    | No                   |
|     40 | apertus-8b                             |   0.743 |        16.1 |                      $1.56 | bfloat16    | No                   |
|     41 | granite-4.0-h-micro-base               |   0.737 |         6.4 |                      $0.90 | bfloat16    | No                   |
|     42 | ministral-3-3b-base                    |   0.737 |         7.7 |                      $1.01 | bfloat16    | No                   |
|     43 | smollm3-3b-base                        |   0.736 |         6.2 |                      $0.86 | bfloat16    | No                   |
|     44 | qwen3.5-4b-base                        |   0.736 |         9.3 |                      $1.29 | bfloat16    | No                   |
|     45 | gemma-4-e2b                            |   0.733 |        10.2 |                      $0.96 | bfloat16    | No                   |
|     46 | qwen3-coder-next-80b-a3b (chat)        |   0.733 |        80.4 |                      $2.53 | FP8         | Yes                  |
|     47 | ling-3.0-tiny-base                     |   0.730 |        16.4 |                      $1.53 | bfloat16    | Yes                  |
|     48 | lfm2.5-24b-a2b-base                    |   0.729 |        47.9 |                      $1.08 | bfloat16    | Yes                  |
|     49 | glm-4.7-flash (chat)                   |   0.726 |        62.4 |                      $1.54 | bfloat16    | Yes                  |
|     50 | gpt-oss-120b (chat)                    |   0.725 |        65.2 |                      $2.69 | MXFP4       | Yes                  |
|     51 | granite-4.0-h-1b-base                  |   0.724 |         2.9 |                      $0.49 | bfloat16    | No                   |
|     52 | minicpm5-2b-base                       |   0.723 |         5.0 |                      $0.69 | bfloat16    | No                   |
|     53 | laguna-s-2.1 (chat)                    |   0.720 |        99.7 |                      $2.61 | NVFP4       | Yes                  |
|     54 | qwen3.5-2b-base                        |   0.719 |         4.5 |                      $0.72 | bfloat16    | No                   |
|     55 | lfm3-1.7b-base                         |   0.710 |         3.5 |                      $0.50 | bfloat16    | No                   |
|     56 | ternary-bonsai-8b (chat)               |   0.708 |         2.3 |                      $1.97 | ternary     | No                   |
|     57 | minicpm5-1b-base                       |   0.706 |         2.2 |                      $0.36 | bfloat16    | No                   |
|     58 | bienenelfe-1.1 (chat)                  |   0.701 |        77.5 |                      $2.17 | FP8         | Yes                  |
|     59 | qwen3.5-0.8b-base                      |   0.701 |         1.7 |                      $0.41 | bfloat16    | No                   |
|     60 | ternary-bonsai-4b (chat)               |   0.698 |         1.1 |                      $1.23 | ternary     | No                   |
|     61 | granite-4.0-h-350m-base                |   0.696 |         0.7 |                      $0.35 | bfloat16    | No                   |
|     62 | bonsai-8b (chat)                       |   0.693 |         1.3 |                      $1.98 | 1-bit       | No                   |
|     63 | bonsai-4b (chat)                       |   0.684 |         0.6 |                      $1.14 | 1-bit       | No                   |
|     64 | longcat-flash-lite (chat)              |   0.667 |       101.8 |                      $2.19 | FP8         | Yes                  |
|     65 | lfm3-vl-2b (chat)                      |   0.633 |         3.8 |                      $0.49 | bfloat16    | No                   |
|     66 | bienenelfe-1 (chat)                    |   0.627 |        78.8 |                      $2.89 | FP8         | Yes                  |
|     67 | gpt-oss-20b (chat)                     |   0.498 |        13.8 |                      $1.67 | MXFP4       | Yes                  |

Models within about 0.0007 of each other could swap on another month's posts: the ranking is noisy.
<!-- results:end -->

[![Score against size in GB, with the Pareto frontier and the mixture-of-experts models marked](docs/charts/all.svg)](https://raw.githubusercontent.com/zachmayer/everything-is-tokens/main/docs/charts/all.svg)

Open the chart and hover over a point to see which model it is.

## Details

LLMs are fundamentally next-token predictors. This is their core skill, and it is remarkably powerful. All of an LLM's capabilities come from its ability to put together long sequences of tokens. String together the right sequence of tokens, and you can prove the Riemann hypothesis (which is, itself, a sequence of perplexing tokens).

That suggests a simple, effective benchmark for open-weight LLMs: give a model out-of-sample text, have it predict each token, and score its predicted probabilities against the actual tokens with cross-entropy.

The easiest way to get out-of-sample texts is to collect them [in the future](https://xkcd.com/209/), after the models have been trained and released. I tested a set of models from November 2026 or before on the 31 posts Zvi Mowshowitz published on [Don't Worry About the Vase](https://thezvi.substack.com/) in December 2026: well-written, hard-to-predict text by an author I'm confident doesn't write with AI, in a field I know well enough to debug by reading. 

## Loss

Cross-entropy is the same thing as logloss, which is the same thing as log perplexity, which is the same thing as negative log-likelihood. I had heard these terms in various contexts for almost a decade before I realized they all measure the *same thing*. Nats and bits are its units, the way meters and feet both measure length: nats use the natural log, bits use log base 2, and 1 nat is 1.44 bits. I measure in nats.

[Perplexity](https://openai.com/index/perplexity-and-intelligence/) is the main measure AI labs target in pretraining, in the sense that it is exactly what they minimize when they run a large backpropagation run. Most labs believe that lower pretraining perplexity is what enables reinforcement learning (RL) fine-tuning for things like "conversational assistant", "AI coding agent" or "paperclip maximizer".

In short, pretraining is all about minimizing perplexity, which is what I measure here.

## ML

I take the model's output probabilities from its softmax layer, compare them to the actual next token in the document (starting with the document's title), and compute the [cross-entropy](https://en.wikipedia.org/wiki/Cross-entropy). Each model uses its own tokenizer, so different models break the document up into different pieces.

I then sum the cross-entropy over the document and divide by the document's bytes, to get the average cross-entropy per byte for the document. This number is comparable across models.

Cross-entropy ranges from 0 (a perfect model) to infinity, and I've never found that range intuitive. So I normalize by the cross-entropy of a baseline model: the distribution of tokens in English (from Wikipedia, in OpenAI's `cl100k_base` tokens), with unknown tokens given a very small probability. The score is 1 − total(model cross-entropy) / total(baseline cross-entropy) over all the documents, as if they were one long text. 0 is the same as randomly guessing likely English tokens, and 1 is a perfect model.

## Compute
I run the experiments on [Modal](https://modal.com), limiting them to models that fit on a single GPU. Cost is the GPU time to load a model and score 1,000 documents, at Modal's list prices. Most of these models would run on a workstation/laptop with sufficient GPU RAM.

## Run it yourself

Requirements:

- Linux with an NVIDIA GPU, or a Mac with Apple silicon
- A [Modal](modal/README.md) account, for `make modal-one` and `make all`

```sh
make help       # every target
make install    # uv, the Python packages and vLLM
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
