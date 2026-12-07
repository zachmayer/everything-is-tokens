# Method details

*Written by Claude Opus 5.5.*

## Documents

**This branch is a trial on one author.** Its only documents are the 22 posts Zvi Mowshowitz published on Don't Worry About the Vase in November 2026 (the `substack` source, domain `commentary`), in place of the 616 documents in 13 domains that `main` scores and the rest of this section describes. The point is text no AI wrote: a blind read by Claude Opus scored every post's own prose 3 or 4 in 100 for LLM writing, and what the posts quote 9 on average, against 46 for November's Global Voices articles read beside them. Just over half of the posts' text is quoted from other people, and an eighth is link addresses; the posts are scored whole. Each post's score and ten hardest words are in [outputs/results/hard-words.md](outputs/results/hard-words.md).

The target is 50 full-length documents in each of 13 domains, all first published in the month. November 2026 has 616: 48 to 50 per domain, except specs with 25 (at most two proposals per project). Collecting runs once the month is over:

1. `et find --month YYYY-MM` runs each source module in `src/everything_is_tokens/collect/sources/` and lists its documents in `inputs/documents.csv`: one row per document, with its domain, source, URL and file name.
2. `et collect --month YYYY-MM` fetches every listed document not yet in `inputs/documents/` and writes it there as Markdown.

Collecting needs `gh auth login` (for GitHub) and `pdftotext` (`make install` installs it). Sources change over time, so the committed documents are the benchmark's input, not a rerun.

| Domain | Source module | Sources |
| --- | --- | --- |
| code | `github` | Files added by merged pull requests in mature open-source repositories |
| math, science | `arxiv` | arXiv papers (v1 that month, CC licensed), from arXiv's HTML |
| biomed | `europepmc` | Open-access case reports and research articles (CC BY or CC0) |
| social | `social` | Humanities and social-science articles (Europe PMC, arXiv econ, Nature's Humanities and Social Sciences Communications) |
| law | `law` | US courts of appeals opinions; Federal Register rules and proposed rules (summary and discussion, not the regulatory text) |
| finance | `econ` | Federal Reserve speeches, notes and FOMC minutes; Congressional Research Service reports; Monthly Labor Review |
| reference, multilingual | `wikipedia` | New Wikipedia articles: English; French, German, Spanish, Japanese, Chinese |
| news | `news` | Global Voices, 360info, EFF Deeplinks |
| dialogue | `dialogue` | UK committee evidence and Hansard; US Congressional Record |
| fiction | `fiction` | SCP Wiki, Backrooms wiki, Wanderers' Library |
| specs | `specs` | Design proposals from open-source projects (PEPs, Rust RFCs, KEPs, EIPs, BIPs and others) |
| commentary | `substack` | Every post of the month from Don't Worry About the Vase (Zvi Mowshowitz), its links kept with their addresses |

Every document:

- has a body of 4,000 to 256,000 UTF-8 bytes
- has at most a quarter of its bytes in paragraphs of 200 or more characters that repeat an earlier one
- has no images, internal links, data URIs or HTML outside code and math

The source modules skip translations, reposts, earlier drafts (a code file or proposal with commits from before the month) and text that says an AI helped write it. The AI check is crude: it looks for an AI tool named as used in papers, code and specs, and for Wikipedia's AI-generated tag. News, fiction, law, finance and dialogue get no AI check. A new document can still quote older text.

Each document keeps its source's license, named in its front matter with the authors where the license asks for them. Every source's license allows modified copies, since converting to Markdown changes the text's format, but one: Don't Worry About the Vase has no license. Its [About page](https://thezvi.substack.com/about) lets anyone republish a post who names Zvi Mowshowitz as the author and links back to it, and says nothing of modified copies.

### Papers

Papers keep the authors' text in reading order:

- the abstract, under `## Abstract`
- the sections, appendices and acknowledgements
- figure and table captions, tables as pipe tables, and math as LaTeX
- footnotes, in a closing `## Notes` section

They drop the title block, references, the journal's declarations (funding, competing interests and the like), author bios, images and supplementary files.

November 2026's documents predate some converter fixes: their arXiv papers lack footnotes, their Europe PMC papers lack acknowledgements, only the biomed papers have the `## Abstract` heading, a table with merged cells can show values under the wrong header, and two Wikipedia articles keep stray `&nbsp;` lines.

## Models

- **One GPU each:** phone-class models, up to about 16 GB of weights, run on an L4 (24 GB); every other model fits on one H100 or H200. Most run in bfloat16. A model whose bfloat16 weights don't fit runs in a lower-precision release from its own lab:
  - 8-bit (FP8): mistral-small-4-119b, nemotron-3-super-120b-a12b, nemotron-labs-3-puzzle-75b-a9b, qwen3.5-122b-a10b, qwen3-next-80b-a3b, qwen3-coder-next-80b-a3b, glm-4.5-air, glm-4.6v, kolibri-1, longcat-flash-lite and ling-2.6-flash-base. FP8 costs a model almost nothing in cross-entropy.
  - 4-bit: gpt-oss-120b and gpt-oss-20b (MXFP4, their only release), qwen3-235b-a22b (GPTQ), and nemotron-3.5-super-vl-120b-a12b and laguna-s-2.1 (NVFP4). 4-bit weights cost a model some cross-entropy. On these Hopper GPUs NVFP4 weights run with bfloat16 activations, so those scores won't match a Blackwell GPU's.

  Marin's float32 weights are rounded to bfloat16. The biggest, qwen3-235b-a22b, has 235B parameters in 125 GB of 4-bit weights. Bonsai and Ternary Bonsai publish their 1-bit and ternary weights written out in bfloat16, so their scores hold for the packed builds phones run.
- **Size:** each model's weights as scored, in GB (`size_gb` in `inputs/models.toml`): what a GPU must hold. For Bonsai and Ternary Bonsai it's the packed build's size.
- **Base models first:** a model's pretrained base checkpoint is used when one fits a single GPU. Otherwise its chat-tuned model gets in, and the results mark it "(chat)".
- **Fresh:** a model's weights must have been committed to Hugging Face before the month began. `make calibrate` records that date in `inputs/calibrations/`, and scoring refuses a model committed later.
- **Model code:** a model with `trust_remote_code = true` runs Python from its Hugging Face repo, at the pinned commit. On Modal, its GPU container sees the weights read-only and has no network.

## Scoring

The scoring code is `src/everything_is_tokens/score/engine.py`. It runs the same way on Modal and on your own GPU.

- **Teacher forcing:** vLLM gives each token's log-probability given the real text before it (`prompt_logprobs`), with prefix caching off and one document per call, so a score never depends on its batch.
- **What's scored:** everything from the `# Title` line on. The front matter isn't scored.
- **Long documents:** windows of 4,094 tokens, each starting half a window after the last, so every token after the first window sees at least 2,047 tokens of context. 4,096 tokens is Marin's limit, so long-context skill is left out on purpose.
- **Start token:** each window starts with one special token, which isn't scored. `make calibrate` tries the tokens the tokenizer puts before text, every start- or end-of-text token the tokenizer and config name, and any special token whose name says it begins a text. It picks the one that gives `inputs/calibrations/calibration.md` (an arXiv abstract that isn't one of the documents) the lowest cross-entropy.
- **Exact text:** a model's tokens must decode back to the exact document.
- **On a Mac:** `make one` runs vLLM on the Mac's GPU through vllm-metal. On apertus-8b, the first two documents land within 0.07% of the H100 scores. Saved scores only come from NVIDIA GPUs.
- **Checked against transformers,** once, on the first document:
  - 13 models agreed with vLLM within 0.08%.
  - Nemotron agreed once a minimum Mamba time step, which transformers 5.22 applies and vLLM doesn't, was removed. Transformers' main branch has the fix.
  - GLM-4.7-Flash differed by 0.5%, and SmolLM3 3B Base by 0.6% over the document's first 4,094 tokens, on an L4.
  - Ling, Kimi Linear and gpt-oss-120b don't run correctly in transformers on one GPU. For them, the check is that vLLM scores two documents that share their first 1,300 tokens identically on those tokens.

## Score

- **Per document:** the cross-entropy (natural log) summed over every token, divided by the document's UTF-8 bytes. Models split the text into different tokens, but every total covers the whole document, so the totals compare the way two compressors' file sizes do.
- **Baseline:** an order-zero Markov chain. It splits the document with OpenAI's `cl100k_base` tokenizer (which none of these models use) and charges each token −ln of its frequency in WikiText-103 (120M tokens of English Wikipedia, `inputs/baseline/cl100k_wikitext103.json`), with add-one smoothing. It costs about 2 nats per byte on English prose and 3 to 4.5 on LaTeX, code and non-English text.
- **Per model:** 1 − (mean model cross-entropy ÷ mean baseline cross-entropy) over all the documents, each weighing the same: McFadden's pseudo-R², pooled. Models rank exactly by mean cross-entropy; the baseline sets the scale but can't reorder them.
- **Within a domain, not across:** each domain's scores compare its models, not the domains. The baseline predicts code, LaTeX and non-English text badly, which raises every score there.
- **Rank ranges:** the documents are resampled with replacement within each domain, 10,000 times, and the models ranked each time. A rank like 4–5 is the middle 95% of a model's ranks. This treats documents as independent, though several share a source.
- **Across months:** the baseline is fixed, so scores compare as long as the mix of documents holds.

## Cost

Cost per 1,000 documents is the GPU time to load the model once and score 1,000 documents at its average time per document, at Modal's list price for the GPU it ran on (`GPU_USD_PER_HOUR` in `src/everything_is_tokens/score/__init__.py`). Container startup isn't counted. This harness scores one document at a time without CUDA graphs, so a server batching documents would cost less.
