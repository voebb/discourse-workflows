PRETTIER_VERSION := 3.6.0

ACTIONLINT ?= actionlint

.PHONY: help format format-check deps-check lint

help:
	@echo "make fomat-check   - Check formatting of YAML and Markdown files"
	@echo "make format        - Format YAML and Markdown files"
	@echo "make lint          - Lint the workflow files"

format:
	npx --yes prettier@$(PRETTIER_VERSION) --write .

format-check:
	npx --yes prettier@$(PRETTIER_VERSION) --check .

deps-check:
	@command -v $(ACTIONLINT) >/dev/null 2>&1 || { \
	  echo "actionlint not found. Visit https://github.com/rhysd/actionlint"; \
	  exit 1; }

lint: deps-check
	$(ACTIONLINT) -verbose
