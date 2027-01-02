# Method details

*Written by Claude (Opus 5.5, Opus 5.6 and Fable 5.2).*

## Documents

The documents are one author's posts: all that Zvi Mowshowitz published in the month on [Don't Worry About the Vase](https://thezvi.substack.com/), long posts on AI and policy that quote and link heavily. December 2026 has 31, of 18,088 to 135,408 bytes each. Giving Tuesday's has a second author: it reproduces Balsa Research's fundraising letter in full.

The point is an author who writes his own words, though he [edits with Opus](https://thezvi.substack.com/p/fable-52-is-the-new-bazooka). A blind read by Claude Opus scored the own prose of every November 2026 post 3 or 4 in 100 for LLM writing, and what the posts quote 9 on average, against 46 for Global Voices articles of the same month read beside them. Just over half of November's text is quoted from other people, some of it from AI models, and an eighth is link addresses.

Once the month is over, `et collect --month YYYY-MM` writes each of its posts to `inputs/documents/` as Markdown and lists them in `inputs/documents.csv`. A post can change after it's collected, so the committed documents are the benchmark's input, not a rerun.

Commit `deff1e1` has collectors for eleven other sources: papers, code, law, news and others.

Each document is a whole post, the text it quotes and its links' addresses included. Of what the author publishes:

- **Kept as written:** headings, lists, quotes, and links with their addresses, less the parameters that track who shared a link (`utm_*`, and `r` on a `substack.com` address).
- **Dropped:** images with their captions, embedded videos and prediction markets, and sponsors' blurbs: December 2026 has one, in [AI #198](https://thezvi.substack.com/p/ai-198-introduction-to-cryptography).
- **Skipped:** posts for paying subscribers; podcasts, threads and videos; and a post with any other kind of embed, until someone decides whether that kind holds the author's text.

Every document:

- has a body of 4,000 to 256,000 UTF-8 bytes
- has at most a quarter of its bytes in paragraphs of 200 or more characters that repeat an earlier one
- has no images, fragment-only links like `#section`, data URIs, HTML or unconverted tables outside code and math

Don't Worry About the Vase has no license. Its [About page](https://thezvi.substack.com/about) lets anyone quote or republish a post who names Zvi Mowshowitz as the author and links back to it, and each document's front matter does both. The page also reserves his right to demand compensation, and asks it of sites that pay guest authors and of anyone who trains an AI on the posts: this benchmark scores models on them and trains none. It says nothing of modified copies, and converting a post to Markdown changes its format.

## Models

- **One GPU each:** phone-class models, up to about 16 GB of weights, run on an L4 (24 GB); every other model fits on one H100 or H200. Most run in bfloat16. A model whose bfloat16 weights don't fit runs in a lower-precision release from its own lab (`precision` in `inputs/models.toml` names each model's):
  - 8-bit (FP8): mistral-small-4-119b, nemotron-3-super-120b-a12b, nemotron-labs-3-puzzle-75b-a9b, qwen3.5-122b-a10b, qwen3-next-80b-a3b, qwen3-coder-next-80b-a3b, glm-4.5-air, glm-4.6v, bienenelfe-1, bienenelfe-1.1, longcat-flash-lite and ling-2.6-flash-base.
  - 4-bit: gpt-oss-120b and gpt-oss-20b (MXFP4, their only release), qwen3-235b-a22b (GPTQ), and nemotron-3.5-super-vl-120b-a12b, laguna-s-2.1 and inkling-2-mini (NVFP4; inkling-2-mini's only release, part of it 8-bit). On these Hopper GPUs NVFP4 weights run with bfloat16 activations, so scores may differ on a Blackwell GPU. How much lower precision costs a model wasn't measured.

  Marin's float32 weights are rounded to bfloat16. The biggest, qwen3-235b-a22b, has 235B parameters in 125 GB of 4-bit weights.
- **Size:** each model's weights as scored, in GB (`size_gb` in `inputs/models.toml`): what a GPU must hold. Bonsai and Ternary Bonsai are the exception: the size is the packed build's, and the scores and costs come from their weights written out in bfloat16, about 13 times bigger for Bonsai 4B.
- **Mixture of experts:** `moe` in `inputs/models.toml` is true when the model's `config.json`, at the pinned commit, counts more than zero experts. Such a model runs only a few of its experts on each token, so it is faster than a dense model of its size.
- **Base models first:** a model's pretrained base checkpoint is used when one fits a single GPU. Otherwise its chat-tuned model gets in, and the results mark it "(chat)".
- **Fresh:** a model's weights must have been committed to Hugging Face before the month began. `make calibrate` records that date in `inputs/calibrations/`, and scoring refuses a model committed later.
- **Model code:** a model with `trust_remote_code = true` runs Python from its Hugging Face repo, at the pinned commit. On Modal, its GPU container sees the weights read-only and has no network.

## Scoring

The scoring code is `src/everything_is_tokens/score/engine.py`. It runs the same way on Modal and on your own GPU.

- **Teacher forcing:** vLLM gives each token's log-probability given the real text before it (`prompt_logprobs`), with prefix caching off and one document per call, so a score never depends on its batch.
- **What's scored:** everything from the `# Title` line on. The front matter isn't scored.
- **Long documents:** windows of 4,094 tokens, each starting half a window after the last, so every token after the first window sees at least 2,047 tokens of context. 4,096 tokens is Marin's limit, so long-context skill is left out on purpose.
- **Start token:** each window starts with one token, which isn't scored. `make calibrate` tries the tokens the tokenizer puts before text, every start- or end-of-text token the tokenizer and config name, any special token whose name says it begins a text, and a newline. It scores `inputs/calibrations/calibration.md`, one of Zvi's long posts from November 2026, with each of them, the way the documents are scored, and the one with the lowest cross-entropy is the model's. No model has an exception. Through November that text was an arXiv abstract of 1,200 bytes, too short to show a token that wrecks a model later in a long text. Changing it raised December's scores by 0.079 for qwen3-235b-a22b, 0.031 for lfm3-vl-2b, 0.011 for granite-4.0-h-350m-base and 0.010 for qwen3.5-122b-a10b, and moved every other model's by less than 0.01. November's scores have the old tokens.
- **Exact text:** a model's tokens must decode back to the exact document.
- **On a Mac:** `make one` runs vLLM on the Mac's GPU through vllm-metal. On apertus-8b, two documents landed within 0.07% of the H100 scores. Saved scores only come from NVIDIA GPUs.
- **Checked against transformers,** once, on one document:
  - 13 models agreed with vLLM within 0.08%.
  - Nemotron agreed once a minimum Mamba time step, which transformers 5.22 applies and vLLM doesn't, was removed. Transformers 5.25 has the fix.
  - GLM-4.7-Flash differed by 0.5%, and SmolLM3 3B Base by 0.6% over the document's first 4,094 tokens, on an L4.
  - Ling, Kimi Linear and gpt-oss-120b don't run correctly in transformers on one GPU. For them, the check is that vLLM scores two documents that share their first 1,300 tokens identically on those tokens.

## Score

- **Per document:** the cross-entropy (natural log) summed over every token, divided by the document's UTF-8 bytes. Models split the text into different tokens, but every total covers the whole document, so the totals compare the way two compressors' file sizes do.
- **Baseline:** an order-zero Markov chain. It splits the document with OpenAI's `cl100k_base` tokenizer (which none of these models use) and charges each token −ln of its frequency in WikiText-103 (120M tokens of English Wikipedia, `inputs/baseline/cl100k_wikitext103.json`), with add-one smoothing. On November 2026's posts it costs 4.6 nats per byte on link addresses and 2.1 on the rest, with each token's cost split evenly over its bytes.
- **Per model:** the documents count as one text. The score is 1 − (the model's total cross-entropy ÷ the baseline's total) over all of them: McFadden's pseudo-R², pooled. A long post counts for more than a short one. Models rank exactly by total cross-entropy; the baseline sets the scale but can't reorder them.
- **How close two models can be:** the ranking is the exact order of the scores, and the sentence under it says how close two models must be for another month's posts to plausibly swap them. For each pair of neighbours in the ranking, that is twice the standard error of the gap between their scores, with the posts as the unit; the sentence gives the median over the pairs, to one significant figure. A gap is a ratio (the two models' difference in total cross-entropy ÷ the baseline's total), so its error comes from how far each post's difference is from its share of the gap. This treats the posts as independent, though one author wrote them all.
- **The chart:** each model's score against its weights' size (above), on a log scale. The Pareto frontier is the models that outscore every model their size or smaller. The chart names them, except those whose labels would cover a marker or another label. Mixture-of-experts models have their own color and marker. Every point has a title (its model's name as the table shows it, score, size, precision and kind) that a browser shows on hover when the SVG is opened on its own: the README embeds the chart as an image, where a browser shows no titles.
- **Across months:** the baseline is fixed, so scores compare as long as the posts' mix of text holds: his own words, what he quotes, and link addresses.

## Cost

Cost per 1,000 documents is the GPU time to load the model once and score 1,000 documents at its average time per document, at Modal's list price on December 1, 2026, for the GPU it ran on (`GPU_USD_PER_HOUR` in `src/everything_is_tokens/score/__init__.py`). Container startup isn't counted. This harness scores one document at a time without CUDA graphs, so a server batching documents would cost less.
