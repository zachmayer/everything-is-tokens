# Everything is Tokens Bench

LLMs are fundamentally next-token predictors. This is their core capability, and it is remarkably powerful. All of an LLM's capabilities come from its ability to put together long sequences of tokens. String together the right sequence of tokens, and you can prove the Riemann hypothesis (which is, itself, a sequence of perplexing tokens).

That suggests a simple, effective benchmark for open-weight LLMs: give a model out-of-sample text, have it predict each token, and score its predicted probabilities against the actual tokens with cross-entropy.

The easiest way to get out-of-sample tokens is to collect them [in the future](https://xkcd.com/209/), after the models have been trained and released. I tested a collection of models from October 2026 or before on documents first published in November 2026.

<!-- results:start -->
|   Rank | Model                               |   Cross-entropy per byte |   Score |   Cost per 1,000 documents |
|-------:|:------------------------------------|-------------------------:|--------:|---------------------------:|
|      1 | gemma-4-31b                         |                    0.339 |   0.872 |                      $2.38 |
|      2 | muse-glimmer-30b (chat)             |                    0.347 |   0.869 |                      $2.16 |
|      3 | gemma-4-26b-a4b                     |                    0.354 |   0.866 |                      $0.86 |
|      4 | falcon-h1-34b-base                  |                    0.358 |   0.865 |                      $3.34 |
|      5 | qwen3.5-35b-a3b-base                |                    0.361 |   0.864 |                      $1.19 |
|    6–7 | qwen3.8-27b (chat)                  |                    0.362 |   0.864 |                      $2.03 |
|    6–7 | ministral-3-14b-base                |                    0.362 |   0.863 |                      $1.09 |
|    8–9 | seed-oss-36b-base                   |                    0.365 |   0.862 |                      $3.10 |
|    8–9 | nemotron-3.5-lightning-30b-a3b-base |                    0.366 |   0.862 |                      $1.01 |
|     10 | kimi-linear-48b-a3b-base            |                    0.367 |   0.862 |                      $1.02 |
|     11 | granite-4.1-30b-base                |                    0.373 |   0.859 |                      $2.07 |
|     12 | marin-32b-base                      |                    0.375 |   0.859 |                      $2.27 |
|     13 | olmo-3-32b                          |                    0.378 |   0.858 |                      $2.35 |
|     14 | apertus-8b                          |                    0.403 |   0.848 |                      $1.02 |
|  15–16 | lfm2.5-24b-a2b-base                 |                    0.407 |   0.847 |                      $0.75 |
|  15–16 | gpt-oss-120b (chat)                 |                    0.410 |   0.845 |                      $1.21 |
|     17 | ling-3.0-tiny-base                  |                    0.414 |   0.844 |                      $1.06 |
|     18 | glm-4.7-flash (chat)                |                    0.423 |   0.841 |                      $1.13 |
<!-- results:end -->

![Score against cost per 1,000 documents, with the Pareto frontier](outputs/results/cost_vs_score.svg)

[Scores by domain](https://zachmayer.github.io/everything-is-tokens/)

## Details

Cross-entropy is the same thing as logloss, which is the same thing as log perplexity. I had heard these three terms in various contexts for almost a decade before I realized they all measure the *same thing*.

[Perplexity](https://openai.com/index/perplexity-and-intelligence/) is the main measure AI labs target in pretraining, in the sense that it is exactly what they minimize when they run a large backpropagation run. Most labs believe that lower pretraining perplexity is what enables reinforcement learning (RL) fine-tuning for things like "conversational assistant", "AI coding agent" or "paperclip maximizer".

In short, pretraining is all about minimizing perplexity, which is what I measure here.

## ML

I take the model's output probabilities from its softmax layer, compare them to the actual next token in the document (starting with the document's title), and compute the [cross-entropy](https://en.wikipedia.org/wiki/Cross-entropy). Each model uses its own tokenizer, so different models break the document up into different pieces.

I then sum the cross-entropy over the document and divide by the document's bytes, to get the average cross-entropy per byte for the document. This number is comparable across models.

Cross-entropy ranges from 0 (a perfect model) to infinity, and I've never found that range intuitive. So I normalize by the cross-entropy of a baseline model: the distribution of tokens in English (from Wikipedia, in OpenAI's `cl100k_base` tokens), with unknown tokens given a very small probability. The score is 1 − mean(model cross-entropy) / mean(baseline cross-entropy) over all the documents. 0 is the same as randomly guessing likely English words, and 1 is a perfect model.

## Compute

I run the experiments on [Modal](https://modal.com), limiting them to models that fit on a single H100 or H200 (most would also run on my Mac laptop). Cost is the GPU time to load a model and score 1,000 documents, at Modal's list prices.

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
