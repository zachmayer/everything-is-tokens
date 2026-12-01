# Inputs

What a run reads. All of it is in git.

- `documents/`: the month's documents, from `make collect MONTH=YYYY-MM`. Each `<domain>_<source>_<hash>.md` holds a front-matter block (URL, first publication, source, domain, license), then `# Title` and the full text as Markdown, with no author line.
- `models.toml`: the panel, one table per model under its short name: the Hugging Face repo, a pinned revision, the Modal GPU, the start token, `trust_remote_code`, and `base` (false for a chat-tuned model). `make calibrate` prints a new model's entry. Changing an entry rescores that model.
- `calibrations/`: one JSON per model from `make calibrate`: the start token it chose, each candidate's loss on `calibration.md` (an arXiv abstract that is not one of the documents), and when the weights were committed.
- `baseline/cl100k_wikitext103.json`: the baseline's token counts, WikiText-103's training split in OpenAI's `cl100k_base` tokens.

[METHOD_DETAILS.md](../METHOD_DETAILS.md) says how each is used.
