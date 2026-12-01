# Running on Modal

[Modal](https://modal.com) rents out GPUs by the second. [app.py](app.py) runs the scoring code that `et score` runs on your own GPU, but on Modal's. Model weights stay in a Modal Volume between runs, and every score lands in `outputs/scores/` on your machine, so `et report` works the same either way.

## Set up

1. Make an account at [modal.com](https://modal.com). It comes with free monthly credits ([pricing](https://modal.com/pricing)).
2. From the repo, run `uv run modal setup`. It opens a browser and saves a token in `~/.modal.toml`, outside the repo.
3. Check the login: `uv run modal profile current` prints your workspace.

## Run

- `make modal-one`: one document, one model (`MODEL=apertus-8b` by default), for about 10 cents. It prints the document's cross-entropy per byte beside the committed result.
- `make all`: every (document, model) pair not yet in `outputs/scores/`, then `et report`. About $20 for a new month: 616 documents and 18 models in November 2026.
- `make calibrate NAME=short-name HF=org/repo`: a new model's start token and `inputs/models.toml` entry.

A run stops with Ctrl-C; the pairs it finished stay cached.

## What it makes on your account

- **An image** with the pinned GPU packages in [`src/everything_is_tokens/score/requirements.txt`](../src/everything_is_tokens/score/requirements.txt). The first run builds it, which takes a few minutes; later runs reuse it.
- **A Volume named `hf-cache`** with each model's weights: 16 GB for apertus-8b, about 1.1 TB for all 18 models. It's a plain Hugging Face cache, so if your workspace already has a Volume of that name, the app shares it. Each download runs once, on a CPU-only container, so no GPU waits for it. Every model is public on Hugging Face, so no Hugging Face token is needed.
- **One GPU container per model**: an H100 or H200, as `inputs/models.toml` says, with the weights Volume mounted read-only and no network. The models run all at once.

## Costs

GPU time at Modal's list prices: H100 $3.95 an hour, H200 $4.54 (`GPU_USD_PER_HOUR` in `src/everything_is_tokens/score/__init__.py`). The README's cost column counts one load and 1,000 documents' scoring per model; a run also pays a minute or two of container startup per model. Volume storage is free up to 1 TiB a month and $0.09 per GiB-month beyond ([pricing](https://modal.com/pricing), checked 2026-12-01); all 18 models' weights, about 1.1 TB (1,020 GiB), fit just under that. If no other project uses the `hf-cache` Volume, `uv run modal volume delete hf-cache` removes the weights.
