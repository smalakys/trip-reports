PY ?= .venv/bin/python
TRIP ?= reports/sample
EXAMPLES := $(patsubst %/trip.yaml,%,$(wildcard examples/*/trip.yaml))
# the first Python 3.11 or newer on the PATH (macOS ships 3.9 as python3)
PYTHON3 ?= $(shell for p in python3.14 python3.13 python3.12 python3.11 python3; do \
	command -v $$p >/dev/null 2>&1 && $$p -c 'import sys; sys.exit(sys.version_info < (3, 11))' 2>/dev/null \
	&& { echo $$p; break; }; done)

.PHONY: setup check sample build preview examples test schema lint typecheck qa coverage clean

setup:            ## create .venv and install the package with map tiles and dev tools
	@test -n "$(PYTHON3)" || { echo "Python 3.11 or newer is needed: see docs/getting-started.md"; exit 1; }
	$(PYTHON3) -m venv .venv
	.venv/bin/pip install -q --upgrade pip
	.venv/bin/pip install -q -e ".[dev,tiles]"
	@command -v gs >/dev/null 2>&1 || echo "note: Ghostscript (gs) is missing, so no web copy of the PDF will be written"
	@echo "ready: .venv/bin/tripreport"

check:            ## say what is installed and what is missing
	@echo "python for setup: $(or $(PYTHON3),MISSING (need 3.11+))"
	@test -x .venv/bin/tripreport && echo "tripreport: installed" || echo "tripreport: not installed (run make setup)"
	@command -v gs >/dev/null 2>&1 && echo "ghostscript: $$(gs --version)" || echo "ghostscript: MISSING (web copy of the PDF)"

sample:           ## write a fictional sample trip to $(TRIP) (git-ignored) to try the tool
	$(PY) -m tripreports.cli sample $(TRIP)

build:            ## build the PDF of $(TRIP) -> $(TRIP)/out/
	$(PY) -m tripreports.cli build $(TRIP) --lang lt

preview:          ## build $(TRIP) and render page images to $(TRIP)/out/preview/
	$(PY) -m tripreports.cli build $(TRIP) --lang lt --png $(TRIP)/out/preview --ppi 80

examples:         ## rebuild the example reports and copy their web PDFs next to each trip file
	@for ex in $(EXAMPLES); do \
		$(PY) -m tripreports.cli build $$ex --lang lt || exit 1; \
		cp $$ex/out/report-lt-web.pdf $$ex/report-lt.pdf; \
	done

test:             ## run the test suite (generates its own sample trip; works offline)
	$(PY) -m pytest -q

schema:           ## regenerate schema/trip.schema.json from the pydantic models
	$(PY) -m tripreports.cli schema --out schema/trip.schema.json

lint:             ## PEP 8, docstrings, imports, naming (ruff; settings in pyproject.toml)
	.venv/bin/ruff check src tests

typecheck:        ## static types (mypy; settings in pyproject.toml)
	.venv/bin/mypy

qa: lint typecheck test   ## everything a change must pass before it is done

coverage:         ## the tests with a line-by-line coverage report
	$(PY) -m pytest -q --cov=tripreports --cov-report=term-missing

clean:
	rm -rf $(TRIP)/out
