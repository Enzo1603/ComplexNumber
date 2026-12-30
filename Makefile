SRC_CORE=complex_number
SRC_TEST=tests

UV=uv

help:
	@echo "Available Commands:"
	@echo " install                 - Sync all dev dependencies with uv."
	@echo " test                    - Run unit tests."
	@echo " test-coverage           - Run unit tests with coverage report."
	@echo " test-coverage-html      - Run unit tests and generate HTML coverage report."
	@echo " lint                    - Run ruff and ty checks."
	@echo " format                  - Format code with ruff."

install:
	$(UV) sync --group dev

test:
	$(UV) run --group test pytest $(SRC_TEST)

test-coverage:
	$(UV) run --group test pytest --cov=$(SRC_CORE) $(SRC_TEST)

test-coverage-html:
	$(UV) run --group test pytest --cov=$(SRC_CORE) $(SRC_TEST) --cov-report=html

lint:
	$(UV) run --group lint ruff check
	$(UV) run --group lint ruff format --check
	$(UV) run --group lint ty check

format:
	$(UV) run --group lint ruff check --fix
	$(UV) run --group lint ruff format
