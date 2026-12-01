.PHONY: all collect audit score report calibrate lint test check help

all: score ## Score new (document, model) pairs on Modal, then rebuild outputs/results/ and the README table
	$(MAKE) report

help: ## List targets
	@grep -E '^[a-z]+:.*##' $(MAKEFILE_LIST) | sed 's/:.*## /\t/'

SOURCES ?= $(basename $(notdir $(filter-out %/__init__.py,$(wildcard src/everything_is_tokens/sources/*.py))))

collect: ## MONTH's documents into inputs/documents/, replacing each source's old ones: make collect MONTH=YYYY-MM [SOURCES=arxiv]
	for source in $(SOURCES); do uv run --locked et collect $$source --month $(MONTH) --limit 50 || exit 1; done

audit: ## This month's documents against last month's (git HEAD), then the lowest- and highest-scoring ones
	uv run --locked et audit

score: ## Score every (document, model) pair not yet in outputs/scores/ (Modal GPUs)
	uv run --locked et score

report: ## outputs/results/ (CSVs and the cost chart) and the README table, from outputs/scores/ (no GPUs)
	uv run --locked et report

calibrate: ## A new model's start token and models.toml entry: make calibrate NAME=short-name HF=org/name [ARGS='--gpu H200 --trust-remote-code --chat']
	uv run --locked et calibrate $(NAME) $(HF) $(ARGS)

lint: ## ruff (lint, format check) and ty
	uv run --locked ruff check .
	uv run --locked ruff format --check .
	uv run --locked ty check

test: ## pytest, offline
	uv run --locked pytest -q

check: lint test ## Everything that gates a push
