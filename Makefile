.PHONY: help lint lint-fix format format-check typecheck quality quality-fix test install

help:
	@echo "Available commands:"
	@echo "  install      - Install dockmock as global command"
	@echo "  lint         - Check code with ruff"
	@echo "  lint-fix     - Fix linting issues automatically"
	@echo "  format       - Format code with black"
	@echo "  format-check - Check code formatting"
	@echo "  typecheck    - Check types with mypy"
	@echo "  quality      - Run all quality checks"
	@echo "  quality-fix  - Fix all quality issues"
	@echo "  test         - Generate test documents"

install:
	uv tool install .

lint:
	uv run ruff check .

lint-fix:
	uv run ruff check --fix .

format:
	uv run black .

format-check:
	uv run black --check .

typecheck:
	uv run mypy src/

quality: lint format-check typecheck

quality-fix: lint-fix format

test:
	uv run python main.py --invoices 2 --statements 1 --tax-letters 1 --random-names --output ./test_output/