# Discourse Workflows

This repository contains reusable GitHub Actions workflows for Discourse themes and plugins.

## Plugin Pipelines

This table tracks GitHub Actions for VÖBB plugins. It includes workflows hosted by this repository and workflows maintained by individual plugins.

| Plugin                                                                        | Discourse version | Status                                                                                                                                                                                                  |
| ----------------------------------------------------------------------------- | ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [wiblio](https://github.com/voebb/wiblio) | `release` | [![Daily build](https://github.com/voebb/wiblio/actions/workflows/daily-build.yml/badge.svg?branch=main)](https://github.com/voebb/wiblio/actions/workflows/daily-build.yml) |
| [wiblio](https://github.com/voebb/wiblio) | `latest` | [![Weekly build](https://github.com/voebb/wiblio/actions/workflows/weekly-build.yml/badge.svg?branch=main)](https://github.com/voebb/wiblio/actions/workflows/weekly-build.yml) |
| [wiblio](https://github.com/voebb/wiblio) | `release`, `latest` | [![Plugin tests](https://github.com/voebb/wiblio/actions/workflows/discourse-plugin.yml/badge.svg?branch=main)](https://github.com/voebb/wiblio/actions/workflows/discourse-plugin.yml) |
| [wiblio](https://github.com/voebb/wiblio) | Version-specific releases | [![d-compat branch](https://github.com/voebb/wiblio/actions/workflows/d-compat-branch.yml/badge.svg?branch=main)](https://github.com/voebb/wiblio/actions/workflows/d-compat-branch.yml) |
| [wiblio-pdf-viewer](https://github.com/voebb/wiblio-pdf-viewer) | 2026.12+ | [![Plugin and browser tests](https://github.com/voebb/wiblio-pdf-viewer/actions/workflows/discourse-plugin.yml/badge.svg?branch=main)](https://github.com/voebb/wiblio-pdf-viewer/actions/workflows/discourse-plugin.yml) |
| [wiblio-pdf-viewer](https://github.com/voebb/wiblio-pdf-viewer) | 2026.12+ | [![d-compat branch](https://github.com/voebb/wiblio-pdf-viewer/actions/workflows/d-compat-branch.yml/badge.svg?branch=main)](https://github.com/voebb/wiblio-pdf-viewer/actions/workflows/d-compat-branch.yml) |
| [wiblio-logo-generator](https://github.com/voebb/wiblio-logo-generator) | — | No GitHub Actions workflow configured |
| [zlb-community](https://github.com/voebb/zlb-community)                       | `release`         | [![Daily build](https://github.com/voebb/zlb-community/actions/workflows/daily-build.yml/badge.svg)](https://github.com/voebb/zlb-community/actions/workflows/daily-build.yml)                          |
| [zlb-community](https://github.com/voebb/zlb-community)                       | `latest`          | [![Weekly build](https://github.com/voebb/zlb-community/actions/workflows/weekly-build.yml/badge.svg)](https://github.com/voebb/zlb-community/actions/workflows/weekly-build.yml)                       |
| [zlb-easy-access](https://github.com/voebb/zlb-easy-access)                   | `release`         | [![Daily build](https://github.com/voebb/zlb-easy-access/actions/workflows/daily-build.yml/badge.svg)](https://github.com/voebb/zlb-easy-access/actions/workflows/daily-build.yml)                      |
| [zlb-easy-access](https://github.com/voebb/zlb-easy-access)                   | `latest`          | [![Weekly build](https://github.com/voebb/zlb-easy-access/actions/workflows/weekly-build.yml/badge.svg)](https://github.com/voebb/zlb-easy-access/actions/workflows/weekly-build.yml)                   |
| [zlb-imprint](https://github.com/voebb/zlb-imprint)                           | `release`         | [![Daily build](https://github.com/voebb/zlb-imprint/actions/workflows/daily-build.yml/badge.svg)](https://github.com/voebb/zlb-imprint/actions/workflows/daily-build.yml)                              |
| [zlb-imprint](https://github.com/voebb/zlb-imprint)                           | `latest`          | [![Weekly build](https://github.com/voebb/zlb-imprint/actions/workflows/weekly-build.yml/badge.svg)](https://github.com/voebb/zlb-imprint/actions/workflows/weekly-build.yml)                           |
| [zlb-topic-type-selection](https://github.com/voebb/zlb-topic-type-selection) | `release`         | [![Daily build](https://github.com/voebb/zlb-topic-type-selection/actions/workflows/daily-build.yml/badge.svg)](https://github.com/voebb/zlb-topic-type-selection/actions/workflows/daily-build.yml)    |
| [zlb-topic-type-selection](https://github.com/voebb/zlb-topic-type-selection) | `latest`          | [![Weekly build](https://github.com/voebb/zlb-topic-type-selection/actions/workflows/weekly-build.yml/badge.svg)](https://github.com/voebb/zlb-topic-type-selection/actions/workflows/weekly-build.yml) |

## Development

Make sure you have [NodeJS](https://nodejs.org/en) (for `npx`) and [actionlint](https://github.com/rhysd/actionlint) installed and use the provided Makefile:

| Command             | Description                             |
| ------------------- | --------------------------------------- |
| `make format-check` | Lint and format YAML and Markdown files |
| `make format`       | Format YAML and Markdown files          |
| `make lint`         | Lint the workflow files                 |
