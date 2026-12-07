# Inputs

All in git.

- `documents.csv`: the month's documents, one row each: domain, source module, URL and file name. `et find` writes it. Add a row and `et collect` adds that document.
- `documents/`: the documents, written by `et collect`. Each file opens with front matter (URL, first publication, source, domain, license and authors), then `# Title` and the full text as Markdown.
- `models.toml`: the models, one table per model under its short name. Its header comment defines each key. `make calibrate` prints a new model's entry.
- `calibrations/`: one JSON per model from `make calibrate`: the start token it chose, each candidate's cross-entropy on `calibration.md` (an arXiv abstract that isn't one of the documents), and when the weights were committed.
- `baseline/cl100k_wikitext103.json`: the baseline's token counts: WikiText-103's training split, in OpenAI's `cl100k_base` tokens.

The documents have no license: each one's `license` is the address of the page with its author's terms, which [METHOD_DETAILS.md](../METHOD_DETAILS.md#documents) sums up. The repo's MIT license covers the code, not the documents.
