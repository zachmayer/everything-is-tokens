# Everything is Tokens Benchmark

Simple, effective benchmark for local LLMs, runable on a single workstation or a high-memory laptop.

Scores range 0-1. Higher = more intelligent.

<!-- results:start -->
|   Rank | Model                                  |   Score |   Cost per 1,000 documents |
|-------:|:---------------------------------------|--------:|---------------------------:|
|      1 | gemma-4-31b                            |   0.774 |                      $3.88 |
|      2 | mistral-small-3.1-24b-base             |   0.769 |                      $2.15 |
|    3–6 | olmo-3-32b                             |   0.767 |                      $2.95 |
|    3–8 | nanbeige4.3-33b-base                   |   0.766 |                      $3.22 |
|    3–7 | nemotron-3.5-super-vl-120b-a12b (chat) |   0.766 |                      $2.52 |
|    3–7 | muse-glimmer-30b (chat)                |   0.766 |                      $2.77 |
|    3–8 | gemma-3-27b                            |   0.766 |                      $3.56 |
|    6–9 | marin-32b-base                         |   0.765 |                      $2.90 |
|   7–11 | gemma-4-26b-a4b                        |   0.765 |                      $1.74 |
|  10–13 | kimi-linear-48b-a3b-base               |   0.764 |                      $1.47 |
|   9–13 | k2-horizon-32b-base                    |   0.764 |                      $3.60 |
|   9–13 | granite-4.1-30b-base                   |   0.764 |                      $2.43 |
|  12–14 | falcon-h1-34b-base                     |   0.763 |                      $4.55 |
|  14–16 | nemotron-3-nano-30b-a3b-base           |   0.763 |                      $1.20 |
|  13–18 | glm-4.6v (chat)                        |   0.762 |                      $2.28 |
|  14–17 | seed-oss-36b-base                      |   0.762 |                      $4.30 |
|  15–18 | nemotron-3.5-lightning-30b-a3b-base    |   0.762 |                      $1.10 |
|  18–21 | mistral-nemo-12b-base                  |   0.761 |                      $1.35 |
|  16–23 | qwen3.8-27b (chat)                     |   0.761 |                      $2.64 |
|  19–22 | ministral-3-14b-base                   |   0.760 |                      $1.42 |
|  19–23 | qwen2.5-32b                            |   0.760 |                      $3.50 |
|  18–24 | nemotron-3-super-120b-a12b (chat)      |   0.760 |                      $2.28 |
|  21–23 | gemma-3-12b                            |   0.759 |                      $1.88 |
|  23–24 | qwen3.5-35b-a3b-base                   |   0.758 |                      $1.79 |
|  25–27 | ling-2.6-flash-base                    |   0.757 |                      $2.73 |
|  25–28 | qwen2.5-14b                            |   0.757 |                      $1.58 |
|  25–28 | joyai-llm-flash-base                   |   0.757 |                      $1.54 |
|  26–31 | nemotron-labs-3-puzzle-75b-a9b (chat)  |   0.755 |                      $2.49 |
|  28–30 | qwen3-30b-a3b-base                     |   0.755 |                      $1.02 |
|  28–31 | mistral-small-4-119b (chat)            |   0.755 |                      $1.95 |
|  29–32 | qwen3-14b-base                         |   0.754 |                      $1.54 |
|  31–34 | gemma-4-e4b                            |   0.753 |                      $1.36 |
|  32–34 | glm-4.5-air (chat)                     |   0.752 |                      $2.15 |
|  33–34 | qwen3-next-80b-a3b (chat)              |   0.752 |                      $2.09 |
|  35–37 | apertus-8b                             |   0.749 |                      $1.36 |
|  35–37 | qwen3.5-9b-base                        |   0.749 |                      $1.15 |
|  35–37 | qwen3.5-122b-a10b (chat)               |   0.748 |                      $1.96 |
|  38–39 | ministral-3-3b-base                    |   0.743 |                      $0.89 |
|  38–39 | smollm3-3b-base                        |   0.742 |                      $0.75 |
|  40–42 | gemma-4-e2b                            |   0.740 |                      $0.85 |
|  40–42 | qwen3.5-4b-base                        |   0.739 |                      $1.15 |
|  41–42 | qwen3-coder-next-80b-a3b (chat)        |   0.739 |                      $2.77 |
|  43–44 | ling-3.0-tiny-base                     |   0.736 |                      $1.44 |
|  44–46 | lfm2.5-24b-a2b-base                    |   0.735 |                      $0.89 |
|  44–46 | granite-4.0-h-micro-base               |   0.735 |                      $0.80 |
|  43–47 | glm-4.7-flash (chat)                   |   0.734 |                      $1.50 |
|  46–47 | gpt-oss-120b (chat)                    |   0.731 |                      $2.36 |
|  48–49 | minicpm5-2b-base                       |   0.729 |                      $0.59 |
|  48–50 | granite-4.0-h-1b-base                  |   0.728 |                      $0.50 |
|  49–50 | laguna-s-2.1 (chat)                    |   0.726 |                      $2.45 |
|     51 | qwen3.5-2b-base                        |   0.723 |                      $0.65 |
|     52 | lfm3-1.7b-base                         |   0.716 |                      $0.46 |
|     53 | ternary-bonsai-8b (chat)               |   0.713 |                      $1.75 |
|     54 | minicpm5-1b-base                       |   0.712 |                      $0.32 |
|     55 | qwen3.5-0.8b-base                      |   0.704 |                      $0.43 |
|     56 | ternary-bonsai-4b (chat)               |   0.702 |                      $1.05 |
|     57 | bonsai-8b (chat)                       |   0.698 |                      $1.76 |
|  58–59 | granite-4.0-h-350m-base                |   0.691 |                      $0.28 |
|  59–60 | bonsai-4b (chat)                       |   0.690 |                      $1.03 |
|  59–61 | qwen3-235b-a22b (chat)                 |   0.681 |                      $4.06 |
|  60–61 | longcat-flash-lite (chat)              |   0.671 |                      $2.10 |
|     62 | kolibri-1 (chat)                       |   0.630 |                      $2.44 |
|     63 | lfm3-vl-2b (chat)                      |   0.605 |                      $0.46 |
|     64 | gpt-oss-20b (chat)                     |   0.497 |                      $1.35 |
<!-- results:end -->

![Score against cost per 1,000 documents, with the Pareto frontier](docs/charts/all.svg)

## Details

LLMs are fundamentally next-token predictors. This is their core skill, and it is remarkably powerful. All of an LLM's capabilities come from its ability to put together long sequences of tokens. String together the right sequence of tokens, and you can prove the Riemann hypothesis (which is, itself, a sequence of perplexing tokens).

That suggests a simple, effective benchmark for open-weight LLMs: give a model out-of-sample text, have it predict each token, and score its predicted probabilities against the actual tokens with cross-entropy.

The easiest way to get out-of-sample texts is to collect them [in the future](https://xkcd.com/209/), after the models have been trained and released. I tested a set of models from October 2026 or before on the 22 posts Zvi Mowshowitz published on [Don't Worry About the Vase](https://thezvi.substack.com/) in November 2026: well-written, hard-to-predict text by an author I'm confident doesn't write with AI, in a field I know well enough to debug by reading. 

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
