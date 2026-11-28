.PHONY: setup lint format test smoke experiment analyze figures dashboard manuscript check sync overleaf-export

PROFILE ?= standard
RUN_ID ?=

setup:
	./scripts/bootstrap.sh

lint:
	uv run ruff check .

format:
	uv run ruff format .
	uv run ruff check --fix .

test:
	uv run pytest

smoke:
	uv run eba run --profile smoke

experiment:
	uv run eba run --profile $(PROFILE)

analyze:
	@test -n "$(RUN_ID)" || (echo "Usage: make analyze RUN_ID=<run-id>" && exit 2)
	uv run eba analyze --run-id $(RUN_ID)

figures:
	uv run eba conceptual-figures
	@if [ -n "$(RUN_ID)" ]; then uv run eba figures --run-id $(RUN_ID); fi

dashboard:
	uv run streamlit run dashboard/app.py

manuscript:
	./scripts/generate_report.sh --manuscript-check

overleaf-export:
	./scripts/export_overleaf.sh

check:
	uv run ruff check .
	uv run ruff format --check .
	uv run pytest
	uv run eba validate-config

sync:
	./scripts/sync_git.sh
