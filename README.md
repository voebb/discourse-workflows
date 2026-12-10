# Discourse Workflows

This repository contains reusable GitHub Actions workflows for Discourse themes and plugins.

## Plugin Pipelines

The [Wiblio plugin](https://github.com/voebb/wiblio) uses the shared workflows
for its [release builds](https://github.com/voebb/wiblio/actions/workflows/daily-build.yml)
and [latest builds](https://github.com/voebb/wiblio/actions/workflows/weekly-build.yml).

| Plugin                                                                        | Discourse version | Status                                                                                                                                                                                                  |
| ----------------------------------------------------------------------------- | ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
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
