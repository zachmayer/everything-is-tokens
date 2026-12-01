# Everything is Tokens Bench

How well open-weight LLMs predict text published after they were trained.

LLMs are fundamentally next-token predictors. That sounds narrow, but it is remarkably powerful: everything an LLM writes, from an email to a proof, is built one predicted token at a time. String together the right sequence of tokens and you can prove the Riemann hypothesis (which is, itself, a sequence of perplexing tokens).

That suggests a simple, effective benchmark for open-weight LLMs: give a model out-of-sample text, have it predict each next token, and score those predictions against the actual tokens with logloss. (Closed models won't do: you need the probability the model gives every token of a document you choose, and their APIs don't report it.)

The easiest place to find such text is [in the future](https://xkcd.com/209/), after the models are trained and released. So I took models released by the end of October 2026 and ran them on 616 documents in 13 domains that their sources date to November 2026: new arXiv papers, court opinions and Wikipedia articles, code, debates and fiction, among others, converted to Markdown and screened for reposts, translations, earlier drafts and, in 8 of the 13 domains, disclosed AI writing. For now, I only test models that fit on a single GPU.

In November 2026:

- gemma-4-31b leads overall and in 8 of the 13 domains. Its score of 0.869 means its logloss per byte is 86.9% below the baseline's (more on the score below).
- gemma-4-26b-a4b comes third, 0.006 behind, at 37% of the cost: $0.83 per 1,000 documents.
- Newer weights don't guarantee a better score: falcon-h1-34b-base, the oldest here (May 2025), ranks fourth.

![Score against cost per 1,000 documents, with the Pareto frontier](outputs/results/cost_vs_score.svg)

<!-- results:start -->
|   Rank | Model                               |   Score |   Cost per 1,000 documents |
|-------:|:------------------------------------|--------:|---------------------------:|
|      1 | gemma-4-31b                         |   0.869 |                      $2.26 |
|      2 | muse-glimmer-30b (chat)             |   0.866 |                      $2.05 |
|      3 | gemma-4-26b-a4b                     |   0.863 |                      $0.83 |
|      4 | falcon-h1-34b-base                  |   0.862 |                      $3.18 |
|      5 | qwen3.8-27b (chat)                  |   0.861 |                      $1.93 |
|      6 | qwen3.5-35b-a3b-base                |   0.860 |                      $1.14 |
|      7 | ministral-3-14b-base                |   0.860 |                      $1.04 |
|      8 | seed-oss-36b-base                   |   0.859 |                      $2.94 |
|      9 | nemotron-3.5-lightning-30b-a3b-base |   0.858 |                      $0.97 |
|     10 | kimi-linear-48b-a3b-base            |   0.858 |                      $0.98 |
|     11 | granite-4.1-30b-base                |   0.856 |                      $1.96 |
|     12 | marin-32b-base                      |   0.855 |                      $2.15 |
|     13 | olmo-3-32b                          |   0.854 |                      $2.23 |
|     14 | apertus-8b                          |   0.845 |                      $0.97 |
|     15 | lfm2.5-24b-a2b-base                 |   0.842 |                      $0.72 |
|     16 | gpt-oss-120b (chat)                 |   0.842 |                      $1.15 |
|     17 | ling-3.0-tiny-base                  |   0.840 |                      $1.02 |
|     18 | glm-4.7-flash (chat)                |   0.837 |                      $1.08 |

For ranks 5–6, 8–9, 9–10, 11–12 and 15–16, the 95% interval of the score difference includes zero (a bootstrap over the documents, 10,000 resamples), so those neighbors may be in either order.
<!-- results:end -->

"(chat)" marks a chat-tuned model, scored because it has no base checkpoint. Base checkpoints come first where they exist, since chat tuning pulls a model away from predicting plain text.

![Each model's score in each domain](outputs/results/domains.svg)

[Sort the scores by any domain](https://zachmayer.github.io/everything-is-tokens/). Compare models within a domain, not domains with each other: the baseline predicts code, LaTeX and non-English text badly, so every model scores higher on them.

## Why perplexity

Logloss, cross-entropy and log perplexity are three names for one number. I heard all three in different contexts for almost a decade before I realized they measure the *same thing*.

[Perplexity](https://openai.com/index/perplexity-and-intelligence/) is the main measure AI labs target in pretraining: it is exactly what a large pretraining run minimizes. Most labs believe lower perplexity is what lets reinforcement learning (RL) fine-tuning turn a model into a "conversational assistant", an "AI coding agent" or a "paperclip maximizer". So this benchmark measures that same loss, per byte, on text newer than the models. [Uncheatable Eval](https://github.com/Jellyfish042/uncheatable_eval) had the same idea, scoring base models on arXiv papers, GitHub code, news, fiction and Wikipedia from the past week or two; this benchmark widens that to thirteen domains and adds a check of each model against the date its weights were committed and a cost for each model.

## How the score works

At every position in a document, starting with its title, I take the model's predicted probabilities for the next token from its softmax layer and compute the [logloss](https://en.wikipedia.org/wiki/Cross-entropy) (−ln of the probability it gave that token) of the token that actually comes next. Each model reads the document with its own tokenizer, so different models break it into different pieces.

I then sum the logloss over the whole document and divide by its length in bytes. Every model sees the same bytes, so this per-byte number compares across models. A document longer than 4,094 tokens is read in overlapping windows, so every token is still predicted, with at least 2,047 tokens of context after the first window.

Logloss runs from 0 (a perfect model) to infinity, a range I've never found intuitive. So I rescale it against a baseline model that ignores context: it splits the document with one fixed tokenizer (OpenAI's `cl100k_base`) and predicts each token from how often it appears in English Wikipedia (a token Wikipedia never uses gets a very small probability). The baseline is the same for every model, so it sets the scale but can't reorder them. The score is `1 - mean(model logloss per byte) / mean(baseline logloss per byte)`, every document weighted equally, so 0 is no better than the baseline and 1 is a perfect model.

## Cost

I run every model on [Modal](https://modal.com), in bfloat16 on a single H100 or H200 (gpt-oss-120b keeps its 4-bit expert weights). Cost is the GPU time to load a model once and score 1,000 documents, at Modal's list prices.

## Run it yourself

You need [uv](https://docs.astral.sh/uv/) and a clone of this repo. Each step is bigger than the last:

1. **One document, one model, on your own GPU.** No Linux machine with an NVIDIA GPU? Start at step 2.
   - Needs: x86-64 Linux, a GPU that handles bfloat16 (Ampere or newer), a driver new enough for CUDA 13 (580 or later), and room for 16 GB of weights plus working memory. Tested on an 80 GB H100.
   - Run `make one`. It downloads apertus-8b into your Hugging Face cache, scores the first document and prints your number beside the committed one, saving no scores. On an H100 they agree to all five digits (`0.000% apart`); another GPU may differ in the last digits.
2. **The same on Modal.** Set up Modal ([modal/README.md](modal/README.md)), then run `make modal-one`, for about 10 cents. It prints the same line.
3. **Everything.** `make all` scores every (document, model) pair not yet in `outputs/scores/` on Modal, then rebuilds the results. The per-token log-probabilities behind the scores aren't in git (the documents and every per-document score are), so on a fresh clone that's every pair: about $20 of GPU time, with the weights (about 1,020 GiB) kept on Modal under its free 1 TiB a month.

`make` lists every target. [METHOD_DETAILS.md](METHOD_DETAILS.md) has the rest of the method, and [inputs/](inputs/README.md) and [outputs/](outputs/README.md) describe the files.
