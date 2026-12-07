# Running on Modal

[Modal](https://modal.com) rents out GPUs by the second. [app.py](app.py) runs the same scoring code as `et score`, on Modal's GPUs. Every score lands in `outputs/scores/` on your machine, so `et report` works the same either way.

## Set up

1. Make an account at [modal.com](https://modal.com). It comes with free monthly credits ([pricing](https://modal.com/pricing)).
2. From the repo, run `uv run modal setup`. It opens a browser and saves a token in `~/.modal.toml`, outside the repo.
3. Check the login: `uv run modal profile current` prints your workspace.
4. For the gated models (`gated = true` in `inputs/models.toml`: Gemma 3): accept Google's licence on [Hugging Face](https://huggingface.co/google/gemma-3-27b-pt), make a [read token](https://huggingface.co/settings/tokens/new?tokenType=fineGrained) for gated repos, and store it as a [Modal secret](https://modal.com/secrets) named `huggingface` with the key `HF_TOKEN`. Only gated models' downloads use it.

## Run

- `make modal-one`: one document, one model (`MODEL=apertus-8b` by default), for about 10 cents, printed beside the committed result.
- `make all`: every (document, model) pair not yet in `outputs/scores/`, then `et report`.
- `make calibrate NAME=short-name HF=org/repo`: a new model's start token and `inputs/models.toml` entry.
- `make prune`: after a month's run, deletes the weights.

Ctrl-C stops a run; the pairs it finished stay cached.

## What it makes on your account

- **An image** with the packages [`uv.lock`](../uv.lock) pins, the `gpu` extra included. The first run builds it in a few minutes; later runs reuse it.
- **A Volume named `everything-is-tokens-weights`** with the models' weights: 16 GB for apertus-8b, about 3.3 TB for November 2026's 64 models. Each model downloads once, on a CPU-only container, so no GPU waits for it.
- **One GPU container per model:** an L4, H100 or H200, as `inputs/models.toml` says, with the weights mounted read-only and no network. The models run all at once.

## Costs

- **GPU time,** at Modal's list prices (`GPU_USD_PER_HOUR` in `src/everything_is_tokens/score/__init__.py`): about $10 to load each model once and score a new month's documents (22 posts and 64 models in November 2026), plus a minute or two of container startup per model. The README's cost column counts one load and 1,000 documents' scoring per model.
- **Storage:** free up to 1 TiB a month, then $0.09 per GiB-month ([pricing](https://modal.com/pricing), checked 2026-12-01). The weights go past that during a run, so `make prune` deletes their Volume afterwards, and the next run downloads them again.
