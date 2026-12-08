"""What every Modal app that runs the models shares: their image, the Volume that keeps their weights, a GPU
container's settings, and download, which fills the Volume. An app takes download in with
app.include(on_modal.app): modal/app.py does, and so can one in a repo that installs this package."""

from pathlib import Path

import modal

from everything_is_tokens.score import ModelSpec

image = (
    modal.Image.debian_slim(python_version="3.12")
    # the versions in this repo's uv.lock, as on your machine, wherever the app is run from
    .uv_sync(str(Path(__file__).parents[2]), extras=["gpu"], uv_version="0.13.9")
    .add_local_python_source("everything_is_tokens")
)
# The models' weights, kept between the runs in a month; make prune deletes the Volume after the last.
weights = modal.Volume.from_name("everything-is-tokens-weights", create_if_missing=True)
HF_HOME = "/root/.cache/huggingface"  # where the engine's Hugging Face downloads go: mount weights here
# GPU containers mount the weights read-only and have no network, to limit what a model that runs its
# own code (trust_remote_code) can reach. Hugging Face stays offline there and writes the model's code to
# the container's own disk. NVRTC, which compiles some 4-bit kernels as a model loads, finds its builtins
# library through LD_LIBRARY_PATH, which Modal leaves unset.
GPU_ENV: dict[str, str | None] = {
    "HF_HUB_OFFLINE": "1",
    "HF_MODULES_CACHE": "/root/hf_modules",
    "LD_LIBRARY_PATH": "/.uv/.venv/lib/python3.12/site-packages/nvidia/cu13/lib",
}
app = modal.App("everything-is-tokens-weights", image=image)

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
