# Everything is Tokens Bench

LLMs are fundamentally next-token predictors. That one skill is remarkably powerful, because everything else an LLM can do comes from it. String together the right sequence of tokens and you can prove the Riemann hypothesis (which is, itself, a sequence of perplexing tokens).

That suggests a simple, effective benchmark: give an LLM out-of-sample text, have it predict each next token, and score those predictions against the actual tokens with logloss.

The easiest place to find such text is [in the future](https://xkcd.com/209/), after the models are trained and released. So I took models released by the end of October 2026 and ran them on documents first published in November 2026.

![Score against cost per 1,000 documents, with the Pareto frontier](outputs/results/cost_vs_score.svg)

<!-- results:start -->
|   Rank | Model                               |   Score |   Cost per 1,000 documents |
|-------:|:------------------------------------|--------:|---------------------------:|
|      1 | gemma-4-31b                         |   0.870 |                      $2.37 |
|      2 | muse-glimmer-30b (chat)             |   0.867 |                      $2.13 |
|      3 | gemma-4-26b-a4b                     |   0.864 |                      $0.90 |
|      4 | falcon-h1-34b-base                  |   0.863 |                      $3.33 |
|      5 | qwen3.8-27b (chat)                  |   0.862 |                      $2.03 |
|      6 | qwen3.5-35b-a3b-base                |   0.862 |                      $1.25 |
|      7 | ministral-3-14b-base                |   0.861 |                      $1.09 |
|      8 | seed-oss-36b-base                   |   0.860 |                      $3.05 |
|      9 | nemotron-3.5-lightning-30b-a3b-base |   0.859 |                      $1.09 |
|     10 | kimi-linear-48b-a3b-base            |   0.859 |                      $1.11 |
|     11 | granite-4.1-30b-base                |   0.857 |                      $2.06 |
|     12 | marin-32b-base                      |   0.856 |                      $2.27 |
|     13 | olmo-3-32b                          |   0.855 |                      $2.31 |
|     14 | apertus-8b                          |   0.846 |                      $1.02 |
|     15 | gpt-oss-120b (chat)                 |   0.843 |                      $1.24 |
|     16 | lfm2.5-24b-a2b-base                 |   0.843 |                      $0.78 |
|     17 | ling-3.0-tiny-base                  |   0.841 |                      $1.12 |
|     18 | glm-4.7-flash (chat)                |   0.838 |                      $1.15 |
<!-- results:end -->

![Each model's score in each domain](outputs/results/domains.svg)

## Details

Logloss, cross-entropy and log perplexity are three names for one number. I heard all three in different contexts for almost a decade before I realized they measure the *same thing*.

[Perplexity](https://openai.com/index/perplexity-and-intelligence/) is the main measure AI labs target in pretraining: it is exactly what a large backpropagation run minimizes. Most labs believe lower perplexity is what lets reinforcement learning (RL) fine-tuning turn a model into a "conversational assistant", an "AI coding agent" or a "paperclip maximizer". So this benchmark measures perplexity directly.

## ML

At every position in a document (everything from its title on), I take the model's predicted probabilities for the next token from its softmax layer and compute the [logloss](https://en.wikipedia.org/wiki/Loss_functions_for_classification#Logistic_loss) of the token that actually comes next. Each model reads the document with its own tokenizer, so different models break it into different pieces.

I then sum the logloss over the whole document and divide by its length in bytes. Every model sees the same bytes, so this per-byte number compares across models.

Logloss runs from 0 (a perfect model) to infinity, a range I've never found intuitive. So I rescale it against a baseline model that ignores context and predicts every token from how often it appears in English Wikipedia (a token Wikipedia never uses gets a very small probability). The score is `1 - sum(model logloss) / sum(baseline logloss)` over all the documents, so 0 is no better than guessing common English words and 1 is a perfect model.

## Compute

I run every model on [Modal](https://modal.com), in bfloat16 on a single H100 or H200, so every model here would also run on my Mac laptop. Cost is each model's GPU time at Modal's list prices.

[Method details](METHOD_DETAILS.md) has the rest. To reproduce these results, start with `make help`.
