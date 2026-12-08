"""A month's documents: the posts substack.py finds that meet item.py's rules."""

import csv
from pathlib import Path

import click

from everything_is_tokens.collect import substack
from everything_is_tokens.collect.item import rejection, render
from everything_is_tokens.inputs import DOCUMENTS

MANIFEST = Path("inputs/documents.csv")


def collect(month: str) -> None:
    """Write each of the month's posts to inputs/documents/ and list them in inputs/documents.csv, printing
    why each other post that changed since the month began is skipped. A document already there stays as it
    is: trash it to write it again. Fails at the end if pandoc lost a post's table."""
    items, lost_tables = [], []
    for url in substack.changed_since(month):
        item = substack.fetch(url)
        if isinstance(item, str):
            skip(url, item)
        elif reason := rejection(item, month):
            skip(url, reason)
        elif "[TABLE]" in item.body:  # what pandoc writes in place of a table Markdown can't hold
            lost_tables.append(url)
        else:
            items.append(item)
    items.sort(key=lambda item: item.file)
    with MANIFEST.open("w", encoding="utf-8", newline="") as file:
        rows = csv.writer(file, lineterminator="\n")
        rows.writerow(["domain", "source", "url", "file"])
        rows.writerows([item.domain, item.source, item.url, item.file] for item in items)
    DOCUMENTS.mkdir(exist_ok=True)
    new = [item for item in items if not (DOCUMENTS / item.file).exists()]
    for item in new:
        (DOCUMENTS / item.file).write_text(render(item), encoding="utf-8", newline="\n")
    click.echo(f"{len(items)} documents, {len(new)} of them new")
    if lost_tables:
        msg = f"pandoc lost a table in {', '.join(lost_tables)}: fix collect/markdown.py and collect again"
        raise click.ClickException(msg)


def skip(url: str, reason: str) -> None:
    click.echo(f"skip {url}: {reason}", err=True)
