# ![Wiblio Workflows · Discourse on GitHub Actions](docs/workflows.svg)

<p align="center">
  <a href="#builds"><strong>Builds</strong></a> &nbsp;·&nbsp;
  <a href="#schedule">Schedule</a> &nbsp;·&nbsp;
  <a href="#compatibility">Compatibility</a> &nbsp;·&nbsp;
  <a href="#shared-workflows">Shared workflows</a> &nbsp;·&nbsp;
  <a href="#zlb">ZLB</a> &nbsp;·&nbsp;
  <a href="#local-checks">Local checks</a>
</p>

## Builds

**1 theme · 5 components · 8 plugins**

Open a project to see its repository. The CI and compatibility links use `main` for Office and Reviews. The other links to workflow files use the Team branch.

| Theme and components                                        | Team files                                                                                      | CI runs                                                                                             |
| ----------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| [Wiblio Theme][discourse-theme-wiblio]                      | [CI][discourse-theme-wiblio-ci] · [d‑compat][discourse-theme-wiblio-d-compat]                   | `main` [![CI on main][discourse-theme-wiblio-badge]][discourse-theme-wiblio-runs]                   |
| [Calendar Event Hover][wiblio-calendar-event-hover]         | [CI][wiblio-calendar-event-hover-ci] · [d‑compat][wiblio-calendar-event-hover-d-compat]         | `main` [![CI on main][wiblio-calendar-event-hover-badge]][wiblio-calendar-event-hover-runs]         |
| [Chat Bubbles][wiblio-chat-bubbles]                         | [CI][wiblio-chat-bubbles-ci] · [d‑compat][wiblio-chat-bubbles-d-compat]                         | `main` [![CI on main][wiblio-chat-bubbles-badge]][wiblio-chat-bubbles-runs]                         |
| [Composer Improvements][wiblio-composer-improvements]       | [CI][wiblio-composer-improvements-ci] · [d‑compat][wiblio-composer-improvements-d-compat]       | `main` [![CI on main][wiblio-composer-improvements-badge]][wiblio-composer-improvements-runs]       |
| [Status Update][wiblio-status-update]                       | [CI][wiblio-status-update-ci] · [d‑compat][wiblio-status-update-d-compat]                       | `main` [![CI on main][wiblio-status-update-badge]][wiblio-status-update-runs]                       |
| [Topic Draft Confirmation][wiblio-topic-draft-confirmation] | [CI][wiblio-topic-draft-confirmation-ci] · [d‑compat][wiblio-topic-draft-confirmation-d-compat] | `main` [![CI on main][wiblio-topic-draft-confirmation-badge]][wiblio-topic-draft-confirmation-runs] |

| Plugins                                             | Workflow files                                                                          | CI runs                                                                                     |
| --------------------------------------------------- | --------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| [Wiblio Community][wiblio]                          | [CI][wiblio-ci] · [d‑compat][wiblio-d-compat]                                           | `main` [![CI on main][wiblio-badge]][wiblio-runs]                                           |
| [Easy Access][wiblio-easy-access]                   | [CI][wiblio-easy-access-ci] · [d‑compat][wiblio-easy-access-d-compat]                   | `Team` [![CI on Team][wiblio-easy-access-badge]][wiblio-easy-access-runs]                   |
| [Imprint][wiblio-imprint]                           | [CI][wiblio-imprint-ci] · [d‑compat][wiblio-imprint-d-compat]                           | `Team` [![CI on Team][wiblio-imprint-badge]][wiblio-imprint-runs]                           |
| [Logo Generator][wiblio-logo-generator]             | [CI][wiblio-logo-generator-ci] · [d‑compat][wiblio-logo-generator-d-compat]             | `Team` [![CI on Team][wiblio-logo-generator-badge]][wiblio-logo-generator-runs]             |
| [Office][wiblio-office]                             | [CI][wiblio-office-ci] · [d‑compat][wiblio-office-d-compat]                             | `main` [![CI on main][wiblio-office-badge]][wiblio-office-runs]                             |
| [PDF Viewer][wiblio-pdf-viewer]                     | [CI][wiblio-pdf-viewer-ci] · [d‑compat][wiblio-pdf-viewer-d-compat]                     | `main` [![CI on main][wiblio-pdf-viewer-badge]][wiblio-pdf-viewer-runs]                     |
| [Reviews][wiblio-reviews]                           | [CI][wiblio-reviews-ci] · [d‑compat][wiblio-reviews-d-compat]                           | `main` [![CI on main][wiblio-reviews-badge]][wiblio-reviews-runs]                           |
| [Topic Type Selection][wiblio-topic-type-selection] | [CI][wiblio-topic-type-selection-ci] · [d‑compat][wiblio-topic-type-selection-d-compat] | `Team` [![CI on Team][wiblio-topic-type-selection-badge]][wiblio-topic-type-selection-runs] |

**Team** means `push/team-20261214`. Each badge opens the runs for its branch.

<details>
<summary><strong>Which Discourse versions do we test?</strong></summary>

- **Theme and components** run against `latest`. Calendar Event Hover adds Node tests. Status Update also checks `release/2026.7`.
- **Wiblio, Easy Access, Imprint, Reviews and Topic Type Selection** test `release` and `latest`.
- **Logo Generator** targets `latest`. **PDF Viewer** tests `latest`, Chromium and Firefox and adds `release` once stable Discourse reaches `2026.12`.
- **[Office][wiblio-office]** pins [Discourse 2026.12.0-latest][office-core] for pushes and pull requests to `main`. Its minimum supported version is `2026.10.0`. The [original plugin][office-source] is by [Ralf Stockmann (@rstockm)][office-author].
- **Compatibility branches** select their matching `release/YYYY.M`. The candidate check uses the exact Core commit.

</details>

## Schedule

Schedules run from the **default branch**. All times are UTC. The `release` and `latest` builds start at 03:00. Select a time or day to see the run history.

| Plugin                                                     | d-compat                                                      | release · latest                                                                             |
| ---------------------------------------------------------- | ------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| [wiblio][wiblio]                                           | [Mon 00:00][wiblio-d-compat-branch-runs]                      | [Mon–Fri][wiblio-daily-build-runs] · [1st and 15th][wiblio-weekly-build-runs]                |
| [wiblio-easy-access][wiblio-easy-access]                   | [Mon 02:17][wiblio-easy-access-d-compat-branch-runs]          | [Mon–Fri][wiblio-easy-access-daily-build-runs] · [Sun][wiblio-easy-access-weekly-build-runs] |
| [wiblio-imprint][wiblio-imprint]                           | [Mon 02:17][wiblio-imprint-d-compat-branch-runs]              | [Mon–Fri][wiblio-imprint-daily-build-runs] · [Sun][wiblio-imprint-weekly-build-runs]         |
| [Office][wiblio-office]                                    | [Mon 02:17][wiblio-office-d-compat-branch-runs]               | —                                                                                            |
| [wiblio-topic-type-selection][wiblio-topic-type-selection] | [Mon 02:17][wiblio-topic-type-selection-d-compat-branch-runs] | —                                                                                            |
| [wiblio-pdf-viewer][wiblio-pdf-viewer]                     | [Mon 00:00][wiblio-pdf-viewer-d-compat-branch-runs]           | —                                                                                            |
| [Reviews][wiblio-reviews]                                  | [Mon 02:17][wiblio-reviews-d-compat-branch-runs]              | [Mon–Fri][wiblio-reviews-daily-build-runs] · [Sun][wiblio-reviews-weekly-build-runs]         |

[Chat Bubbles](https://github.com/voebb/wiblio-chat-bubbles/actions/workflows/d-compat-branch.yml) and [Calendar Event Hover](https://github.com/voebb/wiblio-calendar-event-hover/actions/workflows/d-compat-branch.yml) check compatibility on Mondays at 02:17 UTC. The [PDF viewer](https://github.com/voebb/wiblio-pdf-viewer/actions/workflows/discourse-plugin.yml?query=event%3Aschedule) runs its plugin and browser tests at 04:00 UTC on the same day.

Reviews checks compatibility on Mondays at 02:17 UTC. Office and the projects on the **Team schedule** use the same time once their workflows reach the default branch. The Wiblio community plugin moves its [`latest` build](https://github.com/voebb/wiblio/blob/push/team-20261214/.github/workflows/weekly-build.yml) to Sunday at 03:00.

## Compatibility

The [compatibility template](templates/d-compat-branch.yml.in) covers all 14 Wiblio repositories. The first eligible stable release is **2026.10** for Office, **2026.12** for Logo Generator and PDF Viewer, and **2026.11** for the other eleven projects. Each run checks only the newest stable series. Set up and test older branches separately.

1. **Resolve** the newest stable `vYYYY.M.0` tag and the commit on `release/YYYY.M`. Below the minimum version, the job records a waiting message in the summary.
2. **Test** the default branch against that Core commit before creating a missing `d-compat/YYYY.M` branch. If the default branch moves during the test, rerun the job.
3. **Verify** the compatibility branch with a separate CI run. Existing branches stay in place. The job checks the run ID, commit and result, and links the run in its summary.

For repositories using this template, open **Actions → Maintain d-compat branch → Run workflow** on the default branch to retry. The creation job needs `contents: write` and the CI dispatch needs `actions: write`.

## Shared workflows

| Workflow                                                               | Called by                                                                                                   | Purpose                                                                                           |
| ---------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| [Lint](.github/workflows/lint.yml)                                     | [Pull requests and pushes to main](https://github.com/voebb/discourse-workflows/actions/workflows/lint.yml) | Run compatibility tests, actionlint and Prettier.                                                 |
| [Plugin CI](.github/workflows/plugin-ci.yml)                           | Wiblio and ZLB                                                                                              | Resolve `release` or a versioned release to a Core commit and run the plugin suite.               |
| [Scheduled build](.github/workflows/scheduled-build.yml)               | Wiblio and ZLB                                                                                              | Resolve `floating_ref`. Scheduled runs skip plugin and Core commits that already passed together. |
| [Create d-compat branch](.github/workflows/create-d-compat-branch.yml) | ZLB and Wiblio on `main`                                                                                    | Call the upstream branch workflow and start plugin CI when it creates a branch.                   |

On the Team branch, the Wiblio community plugin pins its shared CI and schedule to [`cbb89c8`](https://github.com/voebb/discourse-workflows/commit/cbb89c85327ffeb8140cf7db0bbb3ca0cf32ad6d). Easy Access and Imprint call Discourse directly for their scheduled builds.

## ZLB

**Deprecated · Existing installations**

Use the Wiblio successors for new installations. Keep these four repositories and their schedules enabled while existing installations depend on them.

| Deprecated plugin                                    | Successor                                                  | Existing runs                                                                                                                                                                                                                  |
| ---------------------------------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [zlb-community][zlb-community]                       | [wiblio][wiblio]                                           | [CI][zlb-community-discourse-plugin-runs] · [d-compat][zlb-community-d-compat-branch-runs] · [release][zlb-community-daily-build-runs] · [latest][zlb-community-weekly-build-runs]                                             |
| [zlb-easy-access][zlb-easy-access]                   | [wiblio-easy-access][wiblio-easy-access]                   | [CI][zlb-easy-access-discourse-plugin-runs] · [d-compat][zlb-easy-access-d-compat-branch-runs] · [release][zlb-easy-access-daily-build-runs] · [latest][zlb-easy-access-weekly-build-runs]                                     |
| [zlb-imprint][zlb-imprint]                           | [wiblio-imprint][wiblio-imprint]                           | [CI][zlb-imprint-discourse-plugin-runs] · [d-compat][zlb-imprint-d-compat-branch-runs] · [release][zlb-imprint-daily-build-runs] · [latest][zlb-imprint-weekly-build-runs]                                                     |
| [zlb-topic-type-selection][zlb-topic-type-selection] | [wiblio-topic-type-selection][wiblio-topic-type-selection] | [CI][zlb-topic-type-selection-discourse-plugin-runs] · [d-compat][zlb-topic-type-selection-d-compat-branch-runs] · [release][zlb-topic-type-selection-daily-build-runs] · [latest][zlb-topic-type-selection-weekly-build-runs] |

All four ZLB plugins call the shared workflows on `main`. Their compatibility check runs on Mondays at 00:00 UTC. They test `release` on weekdays at 03:00 UTC. The file `weekly-build.yml` tests `latest` on the **1st and 15th** at 03:00 UTC.

These callers still pass the optional `label` input and `slack_webhook_url` secret. Keep both in the shared workflow interfaces. The Wiblio workflows do not forward a Slack secret.

## Local checks

With Python 3, Node.js, `npx`, Make and [actionlint](https://github.com/rhysd/actionlint) installed, run these checks from the repository root.

```sh
python3 -B script/test_compat.py
make lint
make format-check
```

<details>
<summary><strong>Sync the 14 repositories with compatibility workflows</strong></summary>

Check out the repositories listed under [Builds](#builds) alongside `discourse-workflows`, using the repository names as folder names. Use `main` for Office and Reviews. Check out the Team branch for the other projects before comparing files.

```sh
python3 -B script/sync_compat.py --check
```

To update the generated files, edit the [template](templates/d-compat-branch.yml.in) or [repository list](script/sync_compat.py) and run `python3 -B script/sync_compat.py`. This writes `.github/workflows/d-compat-branch.yml` in sibling repositories. Review each diff, rerun the check and use `make format` for formatting changes in this repository.

</details>

[discourse-theme-wiblio]: https://github.com/voebb/discourse-theme-wiblio
[discourse-theme-wiblio-ci]: https://github.com/voebb/discourse-theme-wiblio/blob/push/team-20261214/.github/workflows/discourse-theme.yml
[discourse-theme-wiblio-d-compat]: https://github.com/voebb/discourse-theme-wiblio/blob/push/team-20261214/.github/workflows/d-compat-branch.yml
[discourse-theme-wiblio-badge]: https://github.com/voebb/discourse-theme-wiblio/actions/workflows/discourse-theme.yml/badge.svg?branch=main
[discourse-theme-wiblio-runs]: https://github.com/voebb/discourse-theme-wiblio/actions/workflows/discourse-theme.yml?query=branch%3Amain
[wiblio-calendar-event-hover]: https://github.com/voebb/wiblio-calendar-event-hover
[wiblio-calendar-event-hover-ci]: https://github.com/voebb/wiblio-calendar-event-hover/blob/push/team-20261214/.github/workflows/discourse-theme.yml
[wiblio-calendar-event-hover-d-compat]: https://github.com/voebb/wiblio-calendar-event-hover/blob/push/team-20261214/.github/workflows/d-compat-branch.yml
[wiblio-calendar-event-hover-badge]: https://github.com/voebb/wiblio-calendar-event-hover/actions/workflows/discourse-theme.yml/badge.svg?branch=main
[wiblio-calendar-event-hover-runs]: https://github.com/voebb/wiblio-calendar-event-hover/actions/workflows/discourse-theme.yml?query=branch%3Amain
[wiblio-chat-bubbles]: https://github.com/voebb/wiblio-chat-bubbles
[wiblio-chat-bubbles-ci]: https://github.com/voebb/wiblio-chat-bubbles/blob/push/team-20261214/.github/workflows/discourse-theme.yml
[wiblio-chat-bubbles-d-compat]: https://github.com/voebb/wiblio-chat-bubbles/blob/push/team-20261214/.github/workflows/d-compat-branch.yml
[wiblio-chat-bubbles-badge]: https://github.com/voebb/wiblio-chat-bubbles/actions/workflows/discourse-theme.yml/badge.svg?branch=main
[wiblio-chat-bubbles-runs]: https://github.com/voebb/wiblio-chat-bubbles/actions/workflows/discourse-theme.yml?query=branch%3Amain
[wiblio-composer-improvements]: https://github.com/voebb/wiblio-composer-improvements
[wiblio-composer-improvements-ci]: https://github.com/voebb/wiblio-composer-improvements/blob/push/team-20261214/.github/workflows/discourse-theme.yml
[wiblio-composer-improvements-d-compat]: https://github.com/voebb/wiblio-composer-improvements/blob/push/team-20261214/.github/workflows/d-compat-branch.yml
[wiblio-composer-improvements-badge]: https://github.com/voebb/wiblio-composer-improvements/actions/workflows/discourse-theme.yml/badge.svg?branch=main
[wiblio-composer-improvements-runs]: https://github.com/voebb/wiblio-composer-improvements/actions/workflows/discourse-theme.yml?query=branch%3Amain
[wiblio-status-update]: https://github.com/voebb/wiblio-status-update
[wiblio-status-update-ci]: https://github.com/voebb/wiblio-status-update/blob/push/team-20261214/.github/workflows/discourse-theme.yml
[wiblio-status-update-d-compat]: https://github.com/voebb/wiblio-status-update/blob/push/team-20261214/.github/workflows/d-compat-branch.yml
[wiblio-status-update-badge]: https://github.com/voebb/wiblio-status-update/actions/workflows/discourse-theme.yml/badge.svg?branch=main
[wiblio-status-update-runs]: https://github.com/voebb/wiblio-status-update/actions/workflows/discourse-theme.yml?query=branch%3Amain
[wiblio-topic-draft-confirmation]: https://github.com/voebb/wiblio-topic-draft-confirmation
[wiblio-topic-draft-confirmation-ci]: https://github.com/voebb/wiblio-topic-draft-confirmation/blob/push/team-20261214/.github/workflows/discourse-theme.yml
[wiblio-topic-draft-confirmation-d-compat]: https://github.com/voebb/wiblio-topic-draft-confirmation/blob/push/team-20261214/.github/workflows/d-compat-branch.yml
[wiblio-topic-draft-confirmation-badge]: https://github.com/voebb/wiblio-topic-draft-confirmation/actions/workflows/discourse-theme.yml/badge.svg?branch=main
[wiblio-topic-draft-confirmation-runs]: https://github.com/voebb/wiblio-topic-draft-confirmation/actions/workflows/discourse-theme.yml?query=branch%3Amain
[wiblio]: https://github.com/voebb/wiblio
[wiblio-ci]: https://github.com/voebb/wiblio/blob/push/team-20261214/.github/workflows/discourse-plugin.yml
[wiblio-d-compat]: https://github.com/voebb/wiblio/blob/push/team-20261214/.github/workflows/d-compat-branch.yml
[wiblio-badge]: https://github.com/voebb/wiblio/actions/workflows/discourse-plugin.yml/badge.svg?branch=main
[wiblio-runs]: https://github.com/voebb/wiblio/actions/workflows/discourse-plugin.yml?query=branch%3Amain
[wiblio-easy-access]: https://github.com/voebb/wiblio-easy-access
[wiblio-easy-access-ci]: https://github.com/voebb/wiblio-easy-access/blob/push/team-20261214/.github/workflows/discourse-plugin.yml
[wiblio-easy-access-d-compat]: https://github.com/voebb/wiblio-easy-access/blob/push/team-20261214/.github/workflows/d-compat-branch.yml
[wiblio-easy-access-badge]: https://github.com/voebb/wiblio-easy-access/actions/workflows/discourse-plugin.yml/badge.svg?branch=push%2Fteam-20261214
[wiblio-easy-access-runs]: https://github.com/voebb/wiblio-easy-access/actions/workflows/discourse-plugin.yml?query=branch%3Apush%2Fteam-20261214
[wiblio-imprint]: https://github.com/voebb/wiblio-imprint
[wiblio-imprint-ci]: https://github.com/voebb/wiblio-imprint/blob/push/team-20261214/.github/workflows/discourse-plugin.yml
[wiblio-imprint-d-compat]: https://github.com/voebb/wiblio-imprint/blob/push/team-20261214/.github/workflows/d-compat-branch.yml
[wiblio-imprint-badge]: https://github.com/voebb/wiblio-imprint/actions/workflows/discourse-plugin.yml/badge.svg?branch=push%2Fteam-20261214
[wiblio-imprint-runs]: https://github.com/voebb/wiblio-imprint/actions/workflows/discourse-plugin.yml?query=branch%3Apush%2Fteam-20261214
[wiblio-logo-generator]: https://github.com/voebb/wiblio-logo-generator
[wiblio-logo-generator-ci]: https://github.com/voebb/wiblio-logo-generator/blob/push/team-20261214/.github/workflows/discourse-plugin.yml
[wiblio-logo-generator-d-compat]: https://github.com/voebb/wiblio-logo-generator/blob/push/team-20261214/.github/workflows/d-compat-branch.yml
[wiblio-logo-generator-badge]: https://github.com/voebb/wiblio-logo-generator/actions/workflows/discourse-plugin.yml/badge.svg?branch=push%2Fteam-20261214
[wiblio-logo-generator-runs]: https://github.com/voebb/wiblio-logo-generator/actions/workflows/discourse-plugin.yml?query=branch%3Apush%2Fteam-20261214
[wiblio-office]: https://github.com/voebb/wiblio-office/tree/main
[wiblio-office-ci]: https://github.com/voebb/wiblio-office/blob/main/.github/workflows/discourse-plugin.yml
[wiblio-office-d-compat]: https://github.com/voebb/wiblio-office/blob/main/.github/workflows/d-compat-branch.yml
[wiblio-office-badge]: https://github.com/voebb/wiblio-office/actions/workflows/discourse-plugin.yml/badge.svg?branch=main
[wiblio-office-runs]: https://github.com/voebb/wiblio-office/actions/workflows/discourse-plugin.yml?query=branch%3Amain
[office-core]: https://github.com/discourse/discourse/commit/d89a9f5c051c2cccd37158d6f3e14ddfd707eba1
[office-source]: https://github.com/rstockm/discourse-nextcloud-word
[office-author]: https://github.com/rstockm
[wiblio-pdf-viewer]: https://github.com/voebb/wiblio-pdf-viewer
[wiblio-pdf-viewer-ci]: https://github.com/voebb/wiblio-pdf-viewer/blob/push/team-20261214/.github/workflows/discourse-plugin.yml
[wiblio-pdf-viewer-d-compat]: https://github.com/voebb/wiblio-pdf-viewer/blob/push/team-20261214/.github/workflows/d-compat-branch.yml
[wiblio-pdf-viewer-badge]: https://github.com/voebb/wiblio-pdf-viewer/actions/workflows/discourse-plugin.yml/badge.svg?branch=main
[wiblio-pdf-viewer-runs]: https://github.com/voebb/wiblio-pdf-viewer/actions/workflows/discourse-plugin.yml?query=branch%3Amain
[wiblio-reviews]: https://github.com/voebb/wiblio-reviews/tree/main
[wiblio-reviews-ci]: https://github.com/voebb/wiblio-reviews/blob/main/.github/workflows/discourse-plugin.yml
[wiblio-reviews-d-compat]: https://github.com/voebb/wiblio-reviews/blob/main/.github/workflows/d-compat-branch.yml
[wiblio-reviews-badge]: https://github.com/voebb/wiblio-reviews/actions/workflows/discourse-plugin.yml/badge.svg?branch=main
[wiblio-reviews-runs]: https://github.com/voebb/wiblio-reviews/actions/workflows/discourse-plugin.yml?query=branch%3Amain
[wiblio-topic-type-selection]: https://github.com/voebb/wiblio-topic-type-selection
[wiblio-topic-type-selection-ci]: https://github.com/voebb/wiblio-topic-type-selection/blob/push/team-20261214/.github/workflows/discourse-plugin.yml
[wiblio-topic-type-selection-d-compat]: https://github.com/voebb/wiblio-topic-type-selection/blob/push/team-20261214/.github/workflows/d-compat-branch.yml
[wiblio-topic-type-selection-badge]: https://github.com/voebb/wiblio-topic-type-selection/actions/workflows/discourse-plugin.yml/badge.svg?branch=push%2Fteam-20261214
[wiblio-topic-type-selection-runs]: https://github.com/voebb/wiblio-topic-type-selection/actions/workflows/discourse-plugin.yml?query=branch%3Apush%2Fteam-20261214
[wiblio-d-compat-branch-runs]: https://github.com/voebb/wiblio/actions/workflows/d-compat-branch.yml
[wiblio-daily-build-runs]: https://github.com/voebb/wiblio/actions/workflows/daily-build.yml
[wiblio-weekly-build-runs]: https://github.com/voebb/wiblio/actions/workflows/weekly-build.yml
[wiblio-easy-access-d-compat-branch-runs]: https://github.com/voebb/wiblio-easy-access/actions/workflows/d-compat-branch.yml
[wiblio-easy-access-daily-build-runs]: https://github.com/voebb/wiblio-easy-access/actions/workflows/daily-build.yml
[wiblio-easy-access-weekly-build-runs]: https://github.com/voebb/wiblio-easy-access/actions/workflows/weekly-build.yml
[wiblio-imprint-d-compat-branch-runs]: https://github.com/voebb/wiblio-imprint/actions/workflows/d-compat-branch.yml
[wiblio-imprint-daily-build-runs]: https://github.com/voebb/wiblio-imprint/actions/workflows/daily-build.yml
[wiblio-imprint-weekly-build-runs]: https://github.com/voebb/wiblio-imprint/actions/workflows/weekly-build.yml
[wiblio-office-d-compat-branch-runs]: https://github.com/voebb/wiblio-office/actions/workflows/d-compat-branch.yml
[wiblio-topic-type-selection-d-compat-branch-runs]: https://github.com/voebb/wiblio-topic-type-selection/actions/workflows/d-compat-branch.yml
[wiblio-pdf-viewer-d-compat-branch-runs]: https://github.com/voebb/wiblio-pdf-viewer/actions/workflows/d-compat-branch.yml
[wiblio-reviews-d-compat-branch-runs]: https://github.com/voebb/wiblio-reviews/actions/workflows/d-compat-branch.yml
[wiblio-reviews-daily-build-runs]: https://github.com/voebb/wiblio-reviews/actions/workflows/daily-build.yml
[wiblio-reviews-weekly-build-runs]: https://github.com/voebb/wiblio-reviews/actions/workflows/weekly-build.yml
[zlb-community-discourse-plugin-runs]: https://github.com/voebb/zlb-community/actions/workflows/discourse-plugin.yml
[zlb-community-d-compat-branch-runs]: https://github.com/voebb/zlb-community/actions/workflows/d-compat-branch.yml
[zlb-community-daily-build-runs]: https://github.com/voebb/zlb-community/actions/workflows/daily-build.yml
[zlb-community-weekly-build-runs]: https://github.com/voebb/zlb-community/actions/workflows/weekly-build.yml
[zlb-community]: https://github.com/voebb/zlb-community
[zlb-easy-access-discourse-plugin-runs]: https://github.com/voebb/zlb-easy-access/actions/workflows/discourse-plugin.yml
[zlb-easy-access-d-compat-branch-runs]: https://github.com/voebb/zlb-easy-access/actions/workflows/d-compat-branch.yml
[zlb-easy-access-daily-build-runs]: https://github.com/voebb/zlb-easy-access/actions/workflows/daily-build.yml
[zlb-easy-access-weekly-build-runs]: https://github.com/voebb/zlb-easy-access/actions/workflows/weekly-build.yml
[zlb-easy-access]: https://github.com/voebb/zlb-easy-access
[zlb-imprint-discourse-plugin-runs]: https://github.com/voebb/zlb-imprint/actions/workflows/discourse-plugin.yml
[zlb-imprint-d-compat-branch-runs]: https://github.com/voebb/zlb-imprint/actions/workflows/d-compat-branch.yml
[zlb-imprint-daily-build-runs]: https://github.com/voebb/zlb-imprint/actions/workflows/daily-build.yml
[zlb-imprint-weekly-build-runs]: https://github.com/voebb/zlb-imprint/actions/workflows/weekly-build.yml
[zlb-imprint]: https://github.com/voebb/zlb-imprint
[zlb-topic-type-selection-discourse-plugin-runs]: https://github.com/voebb/zlb-topic-type-selection/actions/workflows/discourse-plugin.yml
[zlb-topic-type-selection-d-compat-branch-runs]: https://github.com/voebb/zlb-topic-type-selection/actions/workflows/d-compat-branch.yml
[zlb-topic-type-selection-daily-build-runs]: https://github.com/voebb/zlb-topic-type-selection/actions/workflows/daily-build.yml
[zlb-topic-type-selection-weekly-build-runs]: https://github.com/voebb/zlb-topic-type-selection/actions/workflows/weekly-build.yml
[zlb-topic-type-selection]: https://github.com/voebb/zlb-topic-type-selection
