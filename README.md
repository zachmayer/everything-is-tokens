# Everything is Tokens Bench

LLMs are fundamentally next token predictors. This is their core capability, and it is remarkably powerful. All of LLM's capabilities come from their ability to put together long sequences of tokens. String together the right sequence of tokens, and you can solve the Riemann hypothesis (which is, itself, a sequence of perplexing tokens).

This motivates a simple, yet effective way to benchmark an LLM: find out-of-sample texts, use the LLM to predict next token probabilities on those texts, then compare the predicted probabilities to the actual next token using logloss.

The easiest way to get out-of-sample tokens is to collect them [in the future](https://xkcd.com/209/), after the models have been trained and released. I tested a collection of models from October 2026 or before and ran them on documents first published in November 2026.

![Score against cost per 1,000 documents, with the Pareto frontier](outputs/results/cost_vs_score.svg)

<!-- results:start -->

| Rank | Model | Base | Score | Cost per 1,000 documents |
| ---: | --- | :---: | ---: | ---: |
| 1 | gemma-4-31b | ✓ | 0.870 | $2.37 |
| 2 | muse-glimmer-30b | chat | 0.867 | $2.13 |
| 3 | gemma-4-26b-a4b | ✓ | 0.864 | $0.90 |
| 4 | falcon-h1-34b-base | ✓ | 0.863 | $3.33 |
| 5 | qwen3.8-27b | chat | 0.862 | $2.03 |
| 6 | qwen3.5-35b-a3b-base | ✓ | 0.862 | $1.25 |
| 7 | ministral-3-14b-base | ✓ | 0.861 | $1.09 |
| 8 | seed-oss-36b-base | ✓ | 0.860 | $3.05 |
| 9 | nemotron-3.5-lightning-30b-a3b-base | ✓ | 0.859 | $1.09 |
| 10 | kimi-linear-48b-a3b-base | ✓ | 0.859 | $1.11 |
| 11 | granite-4.1-30b-base | ✓ | 0.857 | $2.06 |
| 12 | marin-32b-base | ✓ | 0.856 | $2.27 |
| 13 | olmo-3-32b | ✓ | 0.855 | $2.31 |
| 14 | apertus-8b | ✓ | 0.846 | $1.02 |
| 15 | gpt-oss-120b | chat | 0.843 | $1.24 |
| 16 | lfm2.5-24b-a2b-base | ✓ | 0.843 | $0.78 |
| 17 | ling-3.0-tiny-base | ✓ | 0.841 | $1.12 |
| 18 | glm-4.7-flash | chat | 0.838 | $1.15 |
<!-- results:end -->

[Scores by domain](outputs/results/domains.svg)

## Details
`make help` — to reproduce my results

Note that "Log Loss" is the same thing as "Cross Entropy," which is the same thing as "Log Perplexity." I had heard these 3 terms in various contexts for almost a decade before I realized they all measure the *same thing*.

[Perplexity](https://openai.com/index/perplexity-and-intelligence/) is the main measure that AI labs target in pertaining, in the sense that this is exactly what they are minimizing when they run a large backpropegation run. Most labs believe that lower pretraining perplexity is what enables Reinforcment Learning (RL) fine tuning for things like "coversational assistant" or "AI coding agent" or "paperclip maximizer".

In short, pertaining is all about minimizing perplexity, which is what we are measuring here.

[Full Methodology](docs/method.md)

## ML
I take the model's output probabilities from the softmax layer. We then compare this vector of probabilities to the next actual token in the document (starting after the document title), and compute (logloss)[https://en.wikipedia.org/wiki/Loss_functions_for_classification#Logistic_loss]. We use the model's own tokenizer to do this, so different models will break the document up into different pieces.

I then sum logloss over the document, and divide by the document's bytes to normalize to average logloss (per byte) for the document. This number is comparable across models.

Logloss ranges from 0 (a perfect model) to +Inf, and I've never found this range to be that intuitive. So I normalize by the logloss of a baseline model: using the distribution of tokens in the english language, and assume unknown tokens have a very small probability. I then use this constant "English language" probability vector to compute baseline logloss and then normalize as 1 - sum(model logloss) / sum(baseline logloss) over the entire corpus of documents. This means that 0 is the same as randomly guessing likely English-language words and 1 is a perfect model.

## Compute
I run the experiments on model, limiting to models I can fit on a single H100 or H200 (these would also be models I could run on my Mac Laptop). Cost is the GPU time to run the experiment for each model, multiplied by Modal list prices. Every model runs in bfloat16 on one GPU. This does't e
