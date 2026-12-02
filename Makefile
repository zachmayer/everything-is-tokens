# Everything is Tokens Benchmark. `make` lists the targets; each runs through uv.
.DEFAULT_GOAL := help
.PHONY: help install one modal-one all prune collect report calibrate lint test check

MODEL ?= apertus-8b
OS := $(shell uname -s)
# uv's installer puts uv in ~/.local/bin
export PATH := $(HOME)/.local/bin:$(PATH)

help: ## This list
	@awk 'BEGIN {FS = ":.*## "} /^##@/ {printf "\n%s\n", substr($$0, 5)} /^[a-z-]+:.*## / {printf "  make %-10s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

##@ Reproduce one result on this machine (Linux with an NVIDIA GPU, or a Mac with Apple silicon)
install: ## pdftotext and uv (apt on Linux, Homebrew on a Mac), then the Python packages with vLLM (the gpu extra)
ifeq ($(OS),Darwin)
	brew install poppler
	command -v uv || brew install uv
else
	sudo apt-get install -y poppler-utils
	command -v uv || curl -LsSf https://astral.sh/uv/install.sh | sh
endif
	uv sync --locked --extra gpu

one: ## Score the first document with MODEL (default apertus-8b) and print it beside the committed result; saves nothing
	uv run --locked --extra gpu et check --model $(MODEL)

##@ Run on Modal (set it up first: modal/README.md)
modal-one: ## The same check on Modal, for about 10 cents; saves nothing
	uv run --locked modal run modal/app.py::check --model $(MODEL)

all: ## Score every missing (document, model) pair on Modal, then rebuild the results (cost: modal/README.md)
	uv run --locked modal run modal/app.py::score
	uv run --locked et report

prune: ## After a month's run, delete the models' weights from Modal, keeping its storage under the free 1 TiB
	uv run --locked modal volume delete everything-is-tokens-weights --yes --allow-missing

##@ The monthly update (.claude/skills/monthly-run/SKILL.md walks through it)
collect: ## MONTH's documents: lists them in inputs/documents.csv, then writes the ones not yet in inputs/documents/ (needs gh auth login): make collect MONTH=YYYY-MM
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
