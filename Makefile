.PHONY: all score report lint test check help

all: score ## Score new (document, model) pairs on Modal, then rebuild results/ and the README table
	$(MAKE) report

help: ## List targets
	@grep -E '^[a-z]+:.*##' $(MAKEFILE_LIST) | sed 's/:.*## /\t/'

score: ## Score every (document, model) pair not yet in scores/ (Modal GPUs)
	uv run --locked bpb score

report: ## results/*.csv and the README table, from scores/ (no GPUs)
	uv run --locked bpb report

lint: ## ruff (lint, format check) and ty
	uv run --locked ruff check .
	uv run --locked ruff format --check .
	uv run --locked ty check

test: ## pytest, offline
	uv run --locked pytest -q

check: lint test ## Everything that gates a push
