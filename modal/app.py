"""The GPU work on Modal: the same engine and the same cache as `et score` and `et calibrate`, on Modal's
GPUs. Weights stay in a Modal Volume between runs; scores land in outputs/scores/ on your machine. Setup
and costs: README.md beside this file.

    uv run modal run modal/app.py::check --model apertus-8b    one document, saving nothing
    uv run modal run modal/app.py::score                       every missing pair, saved
    uv run modal run modal/app.py::calibrate --name NAME --hf ORG/REPO
    uv run modal run modal/app.py::prune                       the models' weights off the Volume
"""

import shutil
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import modal

from everything_is_tokens import inputs
from everything_is_tokens.score import Candidate, ModelSpec, TextResult, cache

image = (
    modal.Image.debian_slim(python_version="3.12")
    .uv_sync(extras=["gpu"], uv_version="0.13.9")  # uv.lock's versions, as on your machine
    .add_local_python_source("everything_is_tokens")
)
weights = modal.Volume.from_name("hf-cache", create_if_missing=True)
app = modal.App("everything-is-tokens", image=image)
HF_HOME = "/root/.cache/huggingface"  # where the engine's Hugging Face downloads go
# GPU containers mount the weights read-only and have no network, to limit what a model that runs its
# own code (trust_remote_code) can reach. Hugging Face stays offline there and writes the model's code to
# the container's own disk.
GPU_ENV: dict[str, str | None] = {"HF_HUB_OFFLINE": "1", "HF_MODULES_CACHE": "/root/hf_modules"}

with image.imports():
    from everything_is_tokens.score import engine


@app.function(timeout=4 * 3600, volumes={HF_HOME: weights}, cpu=2.0, memory=4096)
def download(spec: ModelSpec) -> float:
    """engine.download on a CPU-only container, so no GPU waits for a download."""
    seconds = engine.download(spec)
    weights.commit()
    return seconds


def downloader(*, gated: bool) -> modal.Function:
    """download, carrying the Hugging Face token (the Modal secret "huggingface", key HF_TOKEN) for a gated
    repo such as Gemma 3. Only gated models need that secret, so a run without them never asks for it."""
    return download.with_options(secrets=[modal.Secret.from_name("huggingface")]) if gated else download


@app.function(timeout=4 * 3600, volumes={HF_HOME: weights.read_only()}, env=GPU_ENV, block_network=True)
def score_texts(spec: ModelSpec, texts: list[str]) -> Iterator[TextResult]:
    """engine.score on a GPU (the model's own, set per call)."""
    yield from engine.score(spec, texts)


@app.function(timeout=3600, volumes={HF_HOME: weights.read_only()}, env=GPU_ENV, block_network=True)
def calibrate_on_gpu(spec: ModelSpec, text: str) -> list[Candidate]:
    return engine.calibrate(spec, text)


@app.local_entrypoint()
def score(model: str = "", limit: int = 0) -> None:
    """Score every (document, model) pair not yet in outputs/scores/: all downloads first, then one GPU
    per model, all at once. A model that fails leaves the others' scores in place."""
    models, documents = inputs.load([model] if model else [], limit or None)
    todo = cache.missing(models, documents)
    if not todo:
        print("Every pair is already scored.")
        return
    failed: dict[inputs.Model, BaseException] = {}
    for gated in (False, True):
        group = [model for model in todo if model.gated is gated]
        if group:
            downloads = downloader(gated=gated).map([model.spec for model in group], return_exceptions=True)
            failed |= {
                model: error
                for model, error in zip(group, downloads, strict=True)
                if isinstance(error, Exception)
            }
    with ThreadPoolExecutor(max_workers=len(todo)) as pool:
        futures = {
            pool.submit(score_on_modal, model, docs): model
            for model, docs in todo.items()
            if model not in failed
        }
    failed |= {futures[future]: error for future in futures if (error := future.exception()) is not None}
    if failed:
        raise SystemExit(
            "Models failed:\n" + "\n".join(f"{model.name}: {error!r}" for model, error in failed.items())
        )


def score_on_modal(model: inputs.Model, documents: list[inputs.Document]) -> None:
    for line in cache.score(model, documents, score_texts.with_options(gpu=model.gpu).remote_gen):
        print(line)


@app.local_entrypoint()
def check(model: str, limit: int = 1) -> None:
    """et check on Modal: score one model on the first documents and print each beside the committed
    result, saving no scores."""
    (chosen,), documents = inputs.load([model], limit)
    downloader(gated=chosen.gated).remote(chosen.spec)
    for line in cache.check(chosen, documents, score_texts.with_options(gpu=chosen.gpu).remote_gen):
        print(line)


@app.local_entrypoint()
def calibrate(  # noqa: PLR0913 -- one parameter per command-line option, as et calibrate
    name: str,
    hf: str,
    revision: str = "",
    gpu: str = "H100!",
    *,
    trust_remote_code: bool = False,
    chat: bool = False,
) -> None:
    """et calibrate on Modal: a new model's start token, calibration file and models.toml entry."""
    spec, committed = inputs.new_spec(name, hf, revision or None, gpu, trust_remote_code=trust_remote_code)
    gated = inputs.gated_on_hub(hf)
    downloader(gated=gated).remote(spec)
    candidates = calibrate_on_gpu.with_options(gpu=gpu).remote(
        spec, inputs.read_document(inputs.CALIBRATION).text
    )
    print(inputs.save_calibration(name, spec, committed, candidates, base=not chat, gated=gated))


@app.function(volumes={HF_HOME: weights}, cpu=1.0, timeout=3600)
def delete_weights(repos: list[str]) -> list[str]:
    """Delete these Hugging Face repos' downloads from the Volume; the folders it removed."""
    folders = [Path(HF_HOME) / "hub" / f"models--{repo.replace('/', '--')}" for repo in repos]
    removed = [folder for folder in folders if folder.exists()]
    for folder in removed:
        shutil.rmtree(folder)
    weights.commit()
    return [folder.name for folder in removed]


@app.local_entrypoint()
def prune() -> None:
    """Delete every model's weights from the Volume after a month's run, so it stays under Modal's free
    1 TiB between runs; the next run downloads them again. Other projects' models on the Volume stay."""
    models = inputs.parse_models(inputs.MODELS.read_text(encoding="utf-8"))
    for folder in delete_weights.remote(sorted({model.hf for model in models})):
        print(f"deleted {folder}")
