"""The GPU work on Modal: the engine and the cache that `et score` and `et check` use, on Modal's GPUs. Scores
land in outputs/scores/ on your machine. Setup, commands and costs: README.md beside this file."""

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor

import modal

from everything_is_tokens import inputs
from everything_is_tokens.score import Candidate, ModelSpec, TextResult, cache

image = (
    modal.Image.debian_slim(python_version="3.12")
    .uv_sync(extras=["gpu"], uv_version="0.13.9")  # uv.lock's versions, as on your machine
    .add_local_python_source("everything_is_tokens")
)
# The models' weights, kept between the runs in a month; make prune deletes the Volume after the last.
weights = modal.Volume.from_name("everything-is-tokens-weights", create_if_missing=True)
app = modal.App("everything-is-tokens", image=image)
HF_HOME = "/root/.cache/huggingface"  # where the engine's Hugging Face downloads go
# GPU containers mount the weights read-only and have no network, to limit what a model that runs its
# own code (trust_remote_code) can reach. Hugging Face stays offline there and writes the model's code to
# the container's own disk. NVRTC, which compiles some 4-bit kernels as a model loads, finds its builtins
# library through LD_LIBRARY_PATH, which Modal leaves unset.
GPU_ENV: dict[str, str | None] = {
    "HF_HUB_OFFLINE": "1",
    "HF_MODULES_CACHE": "/root/hf_modules",
    "LD_LIBRARY_PATH": "/.uv/.venv/lib/python3.12/site-packages/nvidia/cu13/lib",
}

with image.imports():
    from everything_is_tokens.score import engine


@app.function(timeout=4 * 3600, volumes={HF_HOME: weights}, cpu=2.0, memory=4096)
def download(spec: ModelSpec) -> None:
    """engine.download on a CPU-only container, so no GPU waits for a download."""
    engine.download(spec)
    weights.commit()


def downloader(*, gated: bool) -> modal.Function:
    """download, carrying the Hugging Face token (the Modal secret "huggingface", key HF_TOKEN) for a gated
    repo such as Gemma 3. Only gated models need that secret, so a run without them never asks for it."""
    return download.with_options(secrets=[modal.Secret.from_name("huggingface")]) if gated else download


@app.function(timeout=4 * 3600, volumes={HF_HOME: weights.read_only()}, env=GPU_ENV, block_network=True)
def score_texts(spec: ModelSpec, texts: list[str]) -> Iterator[TextResult]:
    """engine.score on a GPU (the model's own, set per call)."""
    weights.reload()  # a container kept from an earlier model mounted the Volume before this one's download
    yield from engine.score(spec, texts)


@app.function(timeout=3600, volumes={HF_HOME: weights.read_only()}, env=GPU_ENV, block_network=True)
def calibrate_on_gpu(spec: ModelSpec, text: str) -> list[Candidate]:
    weights.reload()  # as in score_texts
    return engine.calibrate(spec, text)


@app.local_entrypoint()
def score(model: str = "", limit: int = 0) -> None:
    """Score every (document, model) pair not yet in outputs/scores/: each model downloads, then scores on
    its own GPU, all models at once. A model that fails leaves the others' scores in place."""
    models, documents = inputs.load([model] if model else [], limit or None)
    todo = cache.missing(models, documents)
    if not todo:
        print("Every pair is already scored.")
        return
    with ThreadPoolExecutor(max_workers=len(todo)) as pool:
        futures = {pool.submit(download_and_score, model, docs): model for model, docs in todo.items()}
    failed = {futures[future]: error for future in futures if (error := future.exception()) is not None}
    if failed:
        raise SystemExit(
            "Models failed:\n" + "\n".join(f"{model.name}: {error!r}" for model, error in failed.items())
        )


def download_and_score(model: inputs.Model, documents: list[inputs.Document]) -> None:
    downloader(gated=model.gated).remote(model.spec)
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
    precision: str = "bfloat16",
    *,
    trust_remote_code: bool = False,
    chat: bool = False,
    moe: bool = False,
) -> None:
    """et calibrate on Modal: a new model's start token, calibration file and models.toml entry."""
    spec, committed, size_gb = inputs.new_spec(
        name, hf, revision or None, gpu, trust_remote_code=trust_remote_code
    )
    gated = inputs.gated_on_hub(hf)
    downloader(gated=gated).remote(spec)
    candidates = calibrate_on_gpu.with_options(gpu=gpu).remote(
        spec, inputs.read_document(inputs.CALIBRATION).text
    )
    print(
        inputs.save_calibration(
            name,
            spec,
            committed,
            candidates,
            base=not chat,
            gated=gated,
            size_gb=size_gb,
            precision=precision,
            moe=moe,
        )
    )
