# Everything is Tokens Bench. `make` lists the targets; each wraps one command, run through uv.
.DEFAULT_GOAL := help
.PHONY: help one modal-one all collect report calibrate lint test check

MODEL ?= apertus-8b
GPU_PACKAGES := src/everything_is_tokens/score/requirements.txt

help: ## This list
	@awk 'BEGIN {FS = ":.*## "} /^##@/ {printf "\n%s\n", substr($$0, 5)} /^[a-z-]+:.*## / {printf "  make %-10s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

##@ Reproduce one result on your own GPU (Linux with an NVIDIA GPU)
one: ## Score the first document with MODEL (default apertus-8b) and print it beside the committed result; saves nothing
	uv run --locked --with-requirements $(GPU_PACKAGES) et check --model $(MODEL)

##@ Run on Modal (set it up first: modal/README.md)
modal-one: ## The same check on Modal, for about 10 cents; saves nothing
	uv run --locked modal run modal/app.py::check --model $(MODEL)

all: ## Score every missing (document, model) pair on Modal, then rebuild the results (about $20 a month)
	uv run --locked modal run modal/app.py::score
	uv run --locked et report

##@ The monthly update (.claude/skills/monthly-run/SKILL.md walks through it)
collect: ## MONTH's documents: lists them in inputs/urls/, then writes them to an empty inputs/documents/ (needs gh auth login and pdftotext): make collect MONTH=YYYY-MM
	uv run --locked et find --month $(MONTH)
	uv run --locked et collect --month $(MONTH)

report: ## outputs/results/, the README's ranking and docs/index.html, from the cached scores (no GPU)
	uv run --locked et report

calibrate: ## A new model's models.toml entry, on Modal: make calibrate NAME=short-name HF=org/name [ARGS=--chat]
	uv run --locked modal run modal/app.py::calibrate --name $(NAME) --hf $(HF) $(ARGS)

##@ Development
lint: ## ruff (lint, format check) and ty
	uv run --locked ruff check .
	uv run --locked ruff format --check .
	uv run --locked ty check

test: ## pytest, offline once tiktoken has downloaded cl100k_base
	uv run --locked pytest -q

check: lint test ## Everything that gates a push
