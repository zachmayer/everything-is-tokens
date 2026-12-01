"""et, the benchmark's commands. Each one runs on this machine; modal/app.py runs the GPU work on Modal."""

import importlib.metadata
import importlib.util
from datetime import datetime
from types import ModuleType

import click

from everything_is_tokens import collect, inputs, results
from everything_is_tokens.score import TRANSFORMERS_VERSION, VLLM_VERSION, cache

# How to run the GPU commands (score, check, calibrate) on your own GPU
GPU_RUN = "uv run --locked --with-requirements src/everything_is_tokens/score/requirements.txt et"


@click.group()
def main() -> None:
    """Everything is Tokens Bench: how well open-weight LLMs predict text written after they were trained."""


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
    """List MONTH's documents as URLs in inputs/urls/<source>.txt: every source, or just SOURCES (module
    names in src/everything_is_tokens/collect/sources/)."""
    collect.find(month, sources or collect.SOURCES, limit)


@main.command("collect")
@click.argument("sources", nargs=-1, type=click.Choice(collect.SOURCES))
@click.option("--month", required=True, callback=month, help="YYYY-MM: documents first published that month.")
def collect_command(sources: tuple[str, ...], month: str) -> None:
    """Write a document to inputs/documents/ for every URL in inputs/urls/: every source, or just SOURCES.
    Start from an empty inputs/documents/."""
    collect.fetch(month, sources or collect.SOURCES)


@main.command("score")
@click.option("--model", "names", multiple=True, help="Only this model (repeatable).")
@click.option("--limit", type=int, help="Only the first LIMIT documents.")
def score_command(names: tuple[str, ...], limit: int | None) -> None:
    """Score every (document, model) pair not yet in outputs/scores/ on this machine's NVIDIA GPU, printing
    each beside the committed result. modal/app.py does the same on Modal."""
    engine = gpu_engine()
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
    """Score MODEL on the first LIMIT documents with this machine's NVIDIA GPU and print each beside the
    committed result, saving no scores: the quick way to confirm your setup reproduces the published
    numbers. The weights stay in your Hugging Face cache."""
    engine = gpu_engine()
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
    engine = gpu_engine()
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


def gpu_engine() -> ModuleType:
    """score/engine.py, imported only by the commands that run it: it needs vLLM, which installs only
    on Linux, so importing it at the top would stop every other command on a Mac."""
    run_it = f"Run it with the pinned GPU packages, as `make one` does: {GPU_RUN} <command>"
    if importlib.util.find_spec("vllm") is None:
        msg = f"This command runs vLLM on an NVIDIA GPU under Linux. {run_it}. No such GPU: modal/README.md."
        raise click.ClickException(msg)
    installed = {name: importlib.metadata.version(name) for name in ("vllm", "transformers")}
    if installed != {"vllm": VLLM_VERSION, "transformers": TRANSFORMERS_VERSION}:
        msg = (
            f"Installed {installed}, but the scores are made with vllm {VLLM_VERSION} and transformers "
            f"{TRANSFORMERS_VERSION}. {run_it}."
        )
        raise click.ClickException(msg)
    from everything_is_tokens.score import engine  # noqa: PLC0415 -- vLLM installs only on Linux, see above

    return engine
