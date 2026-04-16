# M4 Project Mauro Moyano - LegalMove Contract Analyzer
# Requiere: uv (https://docs.astral.sh/uv/)

UV ?= uv

.PHONY: check-uv install run generate-contracts lint format clean

check-uv:
	@command -v $(UV) >/dev/null 2>&1 || (echo "uv no esta instalado. Ver: https://docs.astral.sh/uv/"; exit 1)

install: check-uv
	$(UV) sync

generate-contracts: check-uv
	$(UV) run python scripts/generate_test_contracts.py

run-pair1: check-uv
	$(UV) run python -m src.main \
		data/test_contracts/pair1_original.png \
		data/test_contracts/pair1_amendment.png

run-pair2: check-uv
	$(UV) run python -m src.main \
		data/test_contracts/pair2_original.png \
		data/test_contracts/pair2_amendment.png

run: check-uv
	@if [ -z "$(ORIGINAL)" ] || [ -z "$(AMENDMENT)" ]; then \
		echo "Usage: make run ORIGINAL=<path> AMENDMENT=<path>"; exit 1; \
	fi
	$(UV) run python -m src.main "$(ORIGINAL)" "$(AMENDMENT)"

lint: check-uv
	$(UV) run ruff check .

format: check-uv
	$(UV) run ruff format .

clean:
	find . -type d -name "__pycache__" -prune -exec rm -rf {} + 2>/dev/null || true
