UPSTREAM_URL := https://github.com/anpaure/pretraining-index.git
UPSTREAM_SHA := 691c5cc060868c8e80b691067a2ca4a731ac06fc
UPSTREAM := data/pretraining-index

.PHONY: help setup data step0 refresh pilot lint test check

help: ## List targets
	@grep -E '^[a-z0-9]+:.*##' $(MAKEFILE_LIST) | sed 's/:.*## /\t/'

setup: ## Install the pinned R packages (renv.lock)
	Rscript -e 'renv::restore(prompt = FALSE)'

$(UPSTREAM):
	git clone --quiet $(UPSTREAM_URL) $(UPSTREAM)
	git -C $(UPSTREAM) checkout --quiet $(UPSTREAM_SHA)

data: $(UPSTREAM) ## Fetch ANPI's archived traces at the pinned commit
	test "$$(git -C $(UPSTREAM) rev-parse HEAD)" = "$(UPSTREAM_SHA)"

step0: data ## Refit ANPI v1 with a lab random effect; writes results/step0/
	UPSTREAM_SHA=$(UPSTREAM_SHA) Rscript R/step0.R $(UPSTREAM) results/step0

refresh: data ## Re-pin upstream to its latest main, then rerun step 0 (parity checks catch changes)
	git -C $(UPSTREAM) fetch --quiet origin main
	perl -pi -e "s/^UPSTREAM_SHA := .*/UPSTREAM_SHA := $$(git -C $(UPSTREAM) rev-parse origin/main)/" Makefile
	git -C $(UPSTREAM) checkout --quiet origin/main
	$(MAKE) step0

pilot: data ## Teacher-forced log-probs for one doc on Modal GPUs (DOC=<doc_id>), then word selection
	uv run --project pilot --locked modal run pilot/score_doc.py --doc-id $(DOC)
	uv run --project pilot --locked modal run pilot/score_doc.py --doc-id $(DOC) --sentences
	uv run --project pilot --locked python pilot/select_words.py pilot/results/$(DOC)
	uv run --project pilot --locked python pilot/highlight.py pilot/results/$(DOC)

lint: ## lintr over R/ and tests/; ruff and ty over pilot/
	uv run --project pilot --locked ruff check pilot
	uv run --project pilot --locked ruff format --check pilot
	uv run --project pilot --locked ty check --project pilot
	Rscript -e 'lints <- c(lintr::lint_dir("R"), lintr::lint_dir("tests")); print(lints); quit(status = length(lints) > 0)'

test: ## testthat unit tests
	Rscript -e 'testthat::test_dir("tests/testthat", stop_on_failure = TRUE)'

check: lint test ## Everything that gates a push
