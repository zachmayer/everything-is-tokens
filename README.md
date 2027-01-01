# Everything is Tokens Benchmark

Simple, effective benchmark for local LLMs, runnable on a single workstation or a high-memory laptop.

A perfect model scores 1, and the [baseline](METHOD_DETAILS.md#score) scores 0. Higher = more intelligent.

<!-- results:start -->
|   Rank | Model                                  |   Score |   Size (GB) |   Cost per 1,000 documents | Precision   | Mixture of experts   |
|-------:|:---------------------------------------|--------:|------------:|---------------------------:|:------------|:---------------------|
|      1 | gemma-4-31b                            |   0.774 |        62.5 |                      $3.88 | bfloat16    | No                   |
|      2 | mistral-small-3.1-24b-base             |   0.769 |        48.0 |                      $2.15 | bfloat16    | No                   |
|      3 | olmo-3-32b                             |   0.767 |        64.5 |                      $2.95 | bfloat16    | No                   |
|      4 | nanbeige4.3-33b-base                   |   0.766 |        66.2 |                      $3.22 | bfloat16    | No                   |
|      5 | nemotron-3.5-super-vl-120b-a12b (chat) |   0.766 |        75.0 |                      $2.52 | NVFP4       | Yes                  |
|      6 | muse-glimmer-30b (chat)                |   0.766 |        59.6 |                      $2.77 | bfloat16    | No                   |
|      7 | gemma-3-27b                            |   0.766 |        54.9 |                      $3.56 | bfloat16    | No                   |
|      8 | marin-32b-base                         |   0.765 |        65.1 |                      $2.90 | bfloat16    | No                   |
|      9 | gemma-4-26b-a4b                        |   0.765 |        51.6 |                      $1.74 | bfloat16    | Yes                  |
|     10 | kimi-linear-48b-a3b-base               |   0.764 |        98.2 |                      $1.47 | bfloat16    | Yes                  |
|     11 | k2-horizon-32b-base                    |   0.764 |        69.6 |                      $3.60 | bfloat16    | No                   |
|     12 | granite-4.1-30b-base                   |   0.764 |        57.7 |                      $2.43 | bfloat16    | No                   |
|     13 | falcon-h1-34b-base                     |   0.763 |        67.3 |                      $4.55 | bfloat16    | No                   |
|     14 | nemotron-3-nano-30b-a3b-base           |   0.763 |        63.2 |                      $1.20 | bfloat16    | Yes                  |
|     15 | glm-4.6v (chat)                        |   0.762 |       110.0 |                      $2.28 | FP8         | Yes                  |
|     16 | seed-oss-36b-base                      |   0.762 |        72.3 |                      $4.30 | bfloat16    | No                   |
|     17 | nemotron-3.5-lightning-30b-a3b-base    |   0.762 |        65.8 |                      $1.10 | bfloat16    | Yes                  |
|     18 | mistral-nemo-12b-base                  |   0.761 |        24.5 |                      $1.35 | bfloat16    | No                   |
|     19 | qwen3.8-27b (chat)                     |   0.761 |        55.6 |                      $2.64 | bfloat16    | No                   |
|     20 | ministral-3-14b-base                   |   0.760 |        27.9 |                      $1.42 | bfloat16    | No                   |
|     21 | qwen2.5-32b                            |   0.760 |        65.5 |                      $3.50 | bfloat16    | No                   |
|     22 | nemotron-3-super-120b-a12b (chat)      |   0.760 |       128.4 |                      $2.28 | FP8         | Yes                  |
|     23 | gemma-3-12b                            |   0.759 |        24.4 |                      $1.88 | bfloat16    | No                   |
|     24 | qwen3.5-35b-a3b-base                   |   0.758 |        71.9 |                      $1.79 | bfloat16    | Yes                  |
|     25 | ling-2.6-flash-base                    |   0.757 |       108.8 |                      $2.73 | FP8         | Yes                  |
|     26 | qwen2.5-14b                            |   0.757 |        29.5 |                      $1.58 | bfloat16    | No                   |
|     27 | joyai-llm-flash-base                   |   0.757 |        98.6 |                      $1.54 | bfloat16    | Yes                  |
|     28 | nemotron-labs-3-puzzle-75b-a9b (chat)  |   0.755 |        83.0 |                      $2.49 | FP8         | Yes                  |
|     29 | qwen3-30b-a3b-base                     |   0.755 |        61.1 |                      $1.02 | bfloat16    | Yes                  |
|     30 | mistral-small-4-119b (chat)            |   0.755 |       120.9 |                      $1.95 | FP8         | Yes                  |
|     31 | qwen3-14b-base                         |   0.754 |        29.5 |                      $1.54 | bfloat16    | No                   |
|     32 | gemma-4-e4b                            |   0.753 |        16.0 |                      $1.36 | bfloat16    | No                   |
|     33 | glm-4.5-air (chat)                     |   0.752 |       112.6 |                      $2.15 | FP8         | Yes                  |
|     34 | qwen3-next-80b-a3b (chat)              |   0.752 |        82.1 |                      $2.09 | FP8         | Yes                  |
|     35 | apertus-8b                             |   0.749 |        16.1 |                      $1.36 | bfloat16    | No                   |
|     36 | qwen3.5-9b-base                        |   0.749 |        19.3 |                      $1.15 | bfloat16    | No                   |
|     37 | qwen3.5-122b-a10b (chat)               |   0.748 |       127.2 |                      $1.96 | FP8         | Yes                  |
|     38 | ministral-3-3b-base                    |   0.743 |         7.7 |                      $0.89 | bfloat16    | No                   |
|     39 | smollm3-3b-base                        |   0.742 |         6.2 |                      $0.75 | bfloat16    | No                   |
|     40 | gemma-4-e2b                            |   0.740 |        10.2 |                      $0.85 | bfloat16    | No                   |
|     41 | qwen3.5-4b-base                        |   0.739 |         9.3 |                      $1.15 | bfloat16    | No                   |
|     42 | qwen3-coder-next-80b-a3b (chat)        |   0.739 |        80.4 |                      $2.77 | FP8         | Yes                  |
|     43 | ling-3.0-tiny-base                     |   0.736 |        16.4 |                      $1.44 | bfloat16    | Yes                  |
|     44 | lfm2.5-24b-a2b-base                    |   0.735 |        47.9 |                      $0.89 | bfloat16    | Yes                  |
|     45 | granite-4.0-h-micro-base               |   0.735 |         6.4 |                      $0.80 | bfloat16    | No                   |
|     46 | glm-4.7-flash (chat)                   |   0.734 |        62.4 |                      $1.50 | bfloat16    | Yes                  |
|     47 | gpt-oss-120b (chat)                    |   0.731 |        65.2 |                      $2.36 | MXFP4       | Yes                  |
|     48 | minicpm5-2b-base                       |   0.729 |         5.0 |                      $0.59 | bfloat16    | No                   |
|     49 | granite-4.0-h-1b-base                  |   0.728 |         2.9 |                      $0.50 | bfloat16    | No                   |
|     50 | laguna-s-2.1 (chat)                    |   0.726 |        99.7 |                      $2.45 | NVFP4       | Yes                  |
|     51 | qwen3.5-2b-base                        |   0.723 |         4.5 |                      $0.65 | bfloat16    | No                   |
|     52 | lfm3-1.7b-base                         |   0.716 |         3.5 |                      $0.46 | bfloat16    | No                   |
|     53 | ternary-bonsai-8b (chat)               |   0.713 |         2.3 |                      $1.75 | ternary     | No                   |
|     54 | minicpm5-1b-base                       |   0.712 |         2.2 |                      $0.32 | bfloat16    | No                   |
|     55 | qwen3.5-0.8b-base                      |   0.704 |         1.7 |                      $0.43 | bfloat16    | No                   |
|     56 | ternary-bonsai-4b (chat)               |   0.702 |         1.1 |                      $1.05 | ternary     | No                   |
|     57 | bonsai-8b (chat)                       |   0.698 |         1.3 |                      $1.76 | 1-bit       | No                   |
|     58 | granite-4.0-h-350m-base                |   0.691 |         0.7 |                      $0.28 | bfloat16    | No                   |
|     59 | bonsai-4b (chat)                       |   0.690 |         0.6 |                      $1.03 | 1-bit       | No                   |
|     60 | qwen3-235b-a22b (chat)                 |   0.681 |       124.5 |                      $4.06 | GPTQ 4-bit  | Yes                  |
|     61 | longcat-flash-lite (chat)              |   0.671 |       101.8 |                      $2.10 | FP8         | Yes                  |
|     62 | kolibri-1 (chat)                       |   0.630 |        78.8 |                      $2.44 | FP8         | Yes                  |
|     63 | lfm3-vl-2b (chat)                      |   0.605 |         3.8 |                      $0.46 | bfloat16    | No                   |
|     64 | gpt-oss-20b (chat)                     |   0.497 |        13.8 |                      $1.35 | MXFP4       | Yes                  |

Models within about 0.001 of each other could swap on another month's posts: the ranking is noisy.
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
