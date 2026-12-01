"""et, the benchmark's commands. Each one runs on this machine; modal/app.py runs the GPU work on Modal."""

import importlib.metadata
import importlib.util
import sys
from datetime import datetime
from types import ModuleType

import click

from everything_is_tokens import collect, inputs, results
from everything_is_tokens.score import TRANSFORMERS_VERSION, VLLM_VERSION, cache

# The pinned vLLM packages the GPU commands (score, check, calibrate) run with on this machine
PACKAGES = f"src/everything_is_tokens/score/requirements{'-mac' if sys.platform == 'darwin' else ''}.txt"


@click.group()
def main() -> None:
    """Everything is Tokens Bench: how well open-weight LLMs predict text published after their training."""


def month(_context: click.Context, _parameter: click.Parameter, value: str) -> str:
    """A --month option's value, checked to be YYYY-MM."""
    try:
        datetime.strptime(value, "%Y-%m")  # noqa: DTZ007 -- a month's name, not a time
    except ValueError as error:
        msg = f"{value!r} isn't YYYY-MM"
        raise click.BadParameter(msg) from error
    return value


@main.command("find")
@click.argument("sources", nargs=-1, type=click.Choice(collect.SOURCES))
@click.option("--month", required=True, callback=month, help="YYYY-MM: documents first published that month.")
@click.option("--limit", default=50, show_default=True, help="Most documents per domain.")
def find_command(sources: tuple[str, ...], month: str, limit: int) -> None:
    """List MONTH's documents in inputs/documents.csv, one row each (domain, source, URL, file): every
    source, or just SOURCES (module names in src/everything_is_tokens/collect/sources/)."""
    collect.find(month, sources or collect.SOURCES, limit)


@main.command("collect")
@click.argument("sources", nargs=-1, type=click.Choice(collect.SOURCES))
@click.option("--month", required=True, callback=month, help="YYYY-MM: documents first published that month.")
def collect_command(sources: tuple[str, ...], month: str) -> None:
    """Write a document to inputs/documents/ for every row of inputs/documents.csv: every source, or just
    SOURCES. Start from an empty inputs/documents/."""
    collect.fetch(month, sources or collect.SOURCES)


@main.command("score")
@click.option("--model", "names", multiple=True, help="Only this model (repeatable).")
@click.option("--limit", type=int, help="Only the first LIMIT documents.")
def score_command(names: tuple[str, ...], limit: int | None) -> None:
    """Score every (document, model) pair not yet in outputs/scores/ on this machine's NVIDIA GPU, printing
    each beside the committed result. modal/app.py does the same on Modal."""
    engine = gpu_engine(saves=True)
    models, documents = load(names, limit)
    todo = cache.missing(models, documents)
    if not todo:
        click.echo(
            "Every pair is already scored, in outputs/scores/. To check one again, saving nothing: make one."
        )
    for model, missing in todo.items():
        engine.download(model.spec)
        for line in cache.score(model, missing, engine.score):
            click.echo(line)


@main.command("check")
@click.option("--model", "name", required=True, help="The model, by its short name in inputs/models.toml.")
@click.option("--limit", default=1, show_default=True, help="Only the first LIMIT documents.")
def check_command(name: str, limit: int) -> None:
    """Score MODEL on the first LIMIT documents with this machine's GPU and print each beside the
    committed result, saving no scores: the quick way to confirm your setup reproduces the published
    numbers. The weights stay in your Hugging Face cache."""
    engine = gpu_engine(saves=False)
    (model,), documents = load((name,), limit)
    engine.download(model.spec)
    for line in cache.check(model, documents, engine.score):
        click.echo(line)


@main.command("calibrate")
@click.argument("name")
@click.argument("hf")
@click.option("--revision", help="A commit of the Hugging Face repo; default: its latest.")
@click.option("--gpu", default="H100!", show_default=True, help="The Modal GPU to score it on.")
@click.option("--trust-remote-code", is_flag=True, help="Run the repo's own model code.")
@click.option("--chat", is_flag=True, help="A chat-tuned model rather than a pretrained base.")
def calibrate_command(  # noqa: PLR0913 -- one parameter per command-line option
    name: str, hf: str, revision: str | None, gpu: str, *, trust_remote_code: bool, chat: bool
) -> None:
    """Pick a new model's start token on this machine's GPU, save its calibration to
    inputs/calibrations/NAME.json and print its inputs/models.toml entry."""
    engine = gpu_engine(saves=True)
    try:
        spec, committed = inputs.new_spec(name, hf, revision, gpu, trust_remote_code=trust_remote_code)
    except ValueError as error:  # a bad name or GPU: a message, not a traceback
        raise click.ClickException(str(error)) from error
    engine.download(spec)
    candidates = engine.calibrate(spec, inputs.read_document(inputs.CALIBRATION).text)
    click.echo(inputs.save_calibration(name, spec, committed, candidates, base=not chat))


@main.command("report")
def report_command() -> None:
    """Rebuild outputs/results/, the README's ranking and docs/index.html from the cached scores."""
    try:
        results.report()
    except ValueError as error:  # missing scores, or inputs that fail their checks
        raise click.ClickException(str(error)) from error


def load(names: tuple[str, ...], limit: int | None) -> tuple[list[inputs.Model], list[inputs.Document]]:
    try:
        return inputs.load(names, limit)
    except ValueError as error:  # inputs that fail their checks: a message, not a traceback
        raise click.ClickException(str(error)) from error


def gpu_engine(*, saves: bool) -> ModuleType:
    """score/engine.py, imported only by the commands that run it: it needs vLLM, which the project's own
    environment doesn't install. A command that saves runs only on Linux, so every saved score and
    calibration comes from an NVIDIA GPU; a Mac (vLLM on Metal) can check a score but not save one."""
    run_it = f"Run it as `make one` does: uv run --locked --with-requirements {PACKAGES} et <command>"
    if saves and sys.platform != "linux":
        msg = "Saved scores all come from NVIDIA GPUs: run this on Linux or Modal. On a Mac, make one checks."
        raise click.ClickException(msg)
    if importlib.util.find_spec("vllm") is None:
        msg = f"This command runs vLLM. {run_it}. No GPU: modal/README.md."
        raise click.ClickException(msg)
    # vLLM's macOS build is versioned like 0.34.0+cpu
    installed = {name: importlib.metadata.version(name).split("+")[0] for name in ("vllm", "transformers")}
    if installed != {"vllm": VLLM_VERSION, "transformers": TRANSFORMERS_VERSION}:
        msg = (
            f"Installed {installed}, but the scores are made with vllm {VLLM_VERSION} and transformers "
            f"{TRANSFORMERS_VERSION}. {run_it}."
        )
        raise click.ClickException(msg)
    from everything_is_tokens.score import engine  # noqa: PLC0415 -- needs vLLM, which only make one adds

    return engine
