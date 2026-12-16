.PHONY: run-dev lint format check

run-dev:
	uv run uvicorn src.main:app --reload

lint:
	uv run ruff check --fix

format:
	uv run ruff format

check:
	uv run ruff check
	uv run ruff format --check
