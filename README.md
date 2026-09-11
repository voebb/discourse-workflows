# Discourse Workflows

This repository contains reusable GitHub Actions workflows for Discourse themes and plugins.

## Development

Make sure you have [NodeJS](https://nodejs.org/en) (for `npx`) and [actionlint](https://github.com/rhysd/actionlint) installed and use the provided Makefile:

| Command             | Description                             |
| ------------------- | --------------------------------------- |
| `make format-check` | Lint and format YAML and Markdown files |
| `make format`       | Format YAML and Markdown files          |
| `make lint`         | Lint the workflow files                 |
