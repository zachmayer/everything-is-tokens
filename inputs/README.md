# Inputs

All in git.

- `documents.csv`: the month's documents, one row each: domain, source module, URL and file name. `et find` writes it. Add a row and `et collect` adds that document.
- `documents/`: the documents, written by `et collect`. Each file has a front-matter block (URL, first publication, source, domain, license, and the authors where the license asks for them), then `# Title` and the full text as Markdown.
- `models.toml`: the models, one table per model under its short name: the Hugging Face repo, a pinned revision, the Modal GPU, the start token, `trust_remote_code`, `base` (false for a chat-tuned model), and `gated` (true when the repo needs an accepted licence and a token). `et calibrate` prints a new model's entry. Changing any key but `base` rescores that model.
- `calibrations/`: one JSON per model from `et calibrate`: the start token it chose, each candidate's cross-entropy on `calibration.md` (an arXiv abstract that isn't one of the documents), and when the weights were committed.
- `baseline/cl100k_wikitext103.json`: the baseline's token counts, WikiText-103's training split in OpenAI's `cl100k_base` tokens.

Each document keeps its source's license, named in its front matter. The repo's MIT license covers the code, not the documents. Contains Parliamentary information licensed under the [Open Parliament Licence v3.0](https://www.parliament.uk/site-information/copyright-parliament/open-parliament-licence/).
