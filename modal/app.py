"""The GPU work on Modal: the same engine and the same cache as `et score` and `et calibrate`, on Modal's
GPUs. Weights stay in a Modal Volume between runs; scores land in outputs/scores/ on your machine. Setup
and costs: README.md beside this file.

    uv run modal run modal/app.py::check --model apertus-8b    one document, saving nothing
    uv run modal run modal/app.py::score                       every missing pair, saved
    uv run modal run modal/app.py::calibrate --name NAME --hf ORG/REPO
"""

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor

import modal

from everything_is_tokens import inputs
from everything_is_tokens.score import REQUIREMENTS, Candidate, ModelSpec, TextResult, cache

image = (
    modal.Image.debian_slim(python_version="3.12")
    .uv_pip_install(requirements=[str(REQUIREMENTS)])
    .add_local_python_source("everything_is_tokens")
)
weights = modal.Volume.from_name("hf-cache", create_if_missing=True)
app = modal.App("everything-is-tokens", image=image)
HF_HOME = "/root/.cache/huggingface"  # where the engine's Hugging Face downloads go
# GPU containers read the weights but can't change them, and have no network: a model that runs its own
# code (trust_remote_code) can't write to a Volume other projects may share or send anything out. Hugging
# Face stays offline there and writes the model's code to the container's own disk.
GPU_ENV: dict[str, str | None] = {"HF_HUB_OFFLINE": "1", "HF_MODULES_CACHE": "/root/hf_modules"}

with image.imports():
    from everything_is_tokens.score import engine


@app.function(timeout=4 * 3600, volumes={HF_HOME: weights}, cpu=2.0, memory=4096)
def download(spec: ModelSpec) -> float:
    """engine.download on a CPU-only container, so no GPU waits for a download."""
    seconds = engine.download(spec)
    weights.commit()
    return seconds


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
    downloads = download.map([model.spec for model in todo], return_exceptions=True)
    failed: dict[inputs.Model, BaseException] = {
        model: error for model, error in zip(todo, downloads, strict=True) if isinstance(error, Exception)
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
    download.remote(chosen.spec)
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
    download.remote(spec)
    candidates = calibrate_on_gpu.with_options(gpu=gpu).remote(
        spec, inputs.read_document(inputs.CALIBRATION).text
    )
    print(inputs.save_calibration(name, spec, committed, candidates, base=not chat))
