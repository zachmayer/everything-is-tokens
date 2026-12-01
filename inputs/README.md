# Inputs

What a run reads. All of it is in git.

- `urls/`: the month's documents as URLs, one `<source>.txt` per source, written by `et find`. Add a URL to a list and `et collect` adds its document; `#` starts a comment line.
- `documents/`: the month's documents, written by `et collect`. Each `<domain>_<source>_<hash>.md` holds a front-matter block (URL, first publication, source, domain, license), then `# Title` and the full text as Markdown, with no author line. `<hash>` is the start of the URL's SHA-1, so a URL always maps to the same file.
- `models.toml`: the models, one table per model under its short name: the Hugging Face repo, a pinned revision, the Modal GPU, the start token, `trust_remote_code`, and `base` (false for a chat-tuned model). `et calibrate` prints a new model's entry. Changing any key but `base` rescores that model.
- `calibrations/`: one JSON per model from `et calibrate`: the start token it chose, each candidate's loss on `calibration.md` (an arXiv abstract that is not one of the documents), and when the weights were committed.
- `baseline/cl100k_wikitext103.json`: the baseline's token counts, WikiText-103's training split in OpenAI's `cl100k_base` tokens.

Each document keeps its source's license, named with its URL in its front matter; the code's license doesn't cover them. They're converted to Markdown and trimmed as [METHOD_DETAILS.md](../METHOD_DETAILS.md) describes. Contains Parliamentary information licensed under the [Open Parliament Licence v3.0](https://www.parliament.uk/site-information/copyright-parliament/open-parliament-licence/).

[METHOD_DETAILS.md](../METHOD_DETAILS.md) says how each is used.
