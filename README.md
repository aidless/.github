# aidless/.github

Default community health files for every repository owned by [`aidless`](https://github.com/aidless).

GitHub automatically uses these files in any repository that does not define its own file of the same type. A repository-level file always wins. Issue templates are all-or-nothing: if a repository has its own `.github/ISSUE_TEMPLATE` content, the defaults here are not used for that repository.

## What is here

| File | Purpose |
| --- | --- |
| `.github/ISSUE_TEMPLATE/bug_report.yml` | Reproducible defect report |
| `.github/ISSUE_TEMPLATE/feature_request.yml` | Focused improvement proposal |
| `.github/ISSUE_TEMPLATE/config.yml` | Disables blank issues; links security and support |
| `.github/PULL_REQUEST_TEMPLATE.md` | Change, verification, risk, and checklist |
| `CONTRIBUTING.md` | Issue-to-PR workflow and review standard |
| `SECURITY.md` | Private vulnerability reporting |
| `SUPPORT.md` | Where to ask for help |
| `CODE_OF_CONDUCT.md` | Community standard |
| `GITHUB_PLAYBOOK.md` | How the portfolio is operated |
| `scripts/validate_defaults.py` | Structural validation of these defaults; `--selftest` proves the check can fail |
| `.github/workflows/validate.yml` | CI for this repository only — workflows are **not** inherited by other repositories |

## Override for one repository

Create the same path inside that repository and edit it there. For example, a repository with a domain-specific bug form can add `.github/ISSUE_TEMPLATE/bug_report.yml`; its own file replaces the default.

## Change the defaults

Edit this repository, open a PR, and verify the rendered form in the PR's **Preview** tab. Because these files are inherited, a change here affects every repository that has not overridden that file.
