# GitHub portfolio playbook

This is the operating system for the `aidless` GitHub account: one intake, one priority queue, one review standard, and one verification trail. It is intentionally lightweight. The goal is to make the next action obvious, not to add process for its own sake.

## 1. Principles

1. **One portfolio.** Every active repository is visible in the portfolio project or explicitly marked as maintained-only or archived.
2. **One intake.** Bugs and features enter through issue forms. A request that is not reproducible is not ready to schedule.
3. **One priority.** An item has exactly one `P0`, `P1`, or `P2` label. Priority means "what gets attention next", not "how interesting it is".
4. **One verification trail.** A PR states the exact command and the observed result. "Tested locally" is not evidence.
5. **Small diffs.** A PR does one thing. Unrelated refactors go in a separate PR.
6. **Direct push is allowed for governance metadata; product and research changes go through a PR.** The exception is deliberate: labels, templates, and documentation should not require a second person when there is only one maintainer.

## 2. Repository tiers

Classify every repository once, then revisit quarterly.

| Tier | Meaning | Default branch activity | What is expected |
| --- | --- | --- | --- |
| **Active** | Current product, research line, or teaching artifact | Changes at least monthly | Issues triaged, CI green, releases tagged |
| **Maintained** | Useful but not under active development | Security and dependency fixes only | Dependabot on, security policy, no new feature promises |
| **Experimental** | A probe, benchmark, or one-off study | Frozen after the conclusion | README states the conclusion and the date; issues may be closed as out of scope |
| **Archive candidate** | Superseded, duplicated, or no longer useful | No changes for 12 months | Archive after moving any reusable artifact |

Archive criteria: no unique code or data, no external users, and no open issue that still matters. Do not archive a repository just because it is old. Archive it when keeping it would mislead someone.

## 3. Intake: issues

All repositories without their own issue forms inherit the defaults from [`aidless/.github`](https://github.com/aidless/.github). A repository can override a form, but it should not silently accept unstructured issues.

### Labels

Use a small vocabulary. The same names and meanings apply everywhere.

| Label | Meaning |
| --- | --- |
| `bug` | Reproducible defect or wrong result |
| `enhancement` | New capability or improvement |
| `documentation` | Documentation-only change |
| `chore` | Maintenance, refactor, tooling, dependency work |
| `P0` | Drop everything; blocks a release or causes data loss |
| `P1` | Important; current cycle |
| `P2` | Normal; backlog |
| `needs-info` | Waiting for a reproduction, version, or decision |
| `blocked` | Cannot proceed because of an external dependency |
| `good first issue` | Self-contained and safe for a new contributor |
| `help wanted` | Maintainer explicitly wants outside help |
| `dependencies` | Dependency update, usually from Dependabot |

Rules:

- Every open issue has at least one type label and one priority label before it enters **Todo**.
- `needs-info` is removed only when the missing detail is present. Do not remove it because the issue is old.
- `P0` is rare. If more than one item is `P0`, the priority system is broken.
- Do not create a label for every repository. If a topic needs a label, it probably needs a milestone or a project field instead.

### Triage decision

For each new issue, choose one:

- **Accept** — reproducible, in scope, and worth doing. Add priority and move to **Todo**.
- **Need info** — add `needs-info` and ask one concrete question.
- **Decline** — explain why, close, and add `wontfix` if the repository uses it.
- **Duplicate** — link the canonical issue and close.

Do not leave an issue in an ambiguous middle state for more than one weekly review.

## 4. Priority: the portfolio project

The GitHub Project is the single queue. Recommended fields:

| Field | Type | Values |
| --- | --- | --- |
| Status | single select | Inbox, Todo, In Progress, In Review, Blocked, Done |
| Priority | single select | P0, P1, P2 |
| Area | single select | Research, Product, Infrastructure, Documentation |
| Effort | single select | S, M, L |
| Target | date | Optional target date |

Recommended views:

- **Inbox** — Status = Inbox, sorted by created date. Triage target: within 48 hours.
- **Now** — Status = In Progress or In Review, grouped by Area. WIP limit: 2 items in progress, 5 in review.
- **Next** — Status = Todo, sorted by Priority then Target.
- **Blocked** — Status = Blocked, with the blocking reason in the issue.
- **Roadmap** — Target date on a timeline, filtered to P0/P1.

Operating rules:

- An item enters **In Progress** only when work has started. Opening a file is not starting.
- An item enters **In Review** only when a PR exists and CI has run.
- **Done** means merged, released, or explicitly closed with a reason. A merged PR with a failing release is not done.
- The project is a queue, not an archive. Archive Done items monthly.

## 5. Delivery: branches and pull requests

### Branch naming

```text
fix/<short-slug>
feat/<short-slug>
docs/<short-slug>
chore/<short-slug>
```

### PR contract

Every PR answers four questions:

1. **What changed?** One or two sentences.
2. **Why?** The problem, constraint, or decision. Link the issue.
3. **How was it verified?** Exact command and relevant output.
4. **How is it rolled back?** The revert path, or why rollback is trivial.

### Review and merge

- Squash merge by default. The squash message should be a useful commit message, not a list of fixups.
- Resolve every review conversation before merge.
- A reviewer blocks only for a concrete failure mode, a missing test, or a violated constraint.
- Delete the branch after merge.
- Do not merge a PR with a failing required check. If the check is flaky, fix the check or document the exception in the PR.

## 6. Branch protection baseline

Every non-archived repository with a default branch should have:

- force pushes disabled;
- branch deletion disabled;
- conversation resolution required;
- admin enforcement off for a solo maintainer, so emergency recovery remains possible.

Required status checks are added only when the repository has a stable CI workflow with a known check name. Requiring a check that does not exist blocks every PR. For repositories without stable CI, the baseline is protection without required checks.

**Plan limit (decided 2026-12-04):** the account stays on GitHub Free. Private repositories cannot use branch protection or native secret scanning, and this is accepted rather than pending an upgrade. For those repositories the standing controls are the shared `secret-scan` workflow (§8), the local `pre-push` hook, and the rule that research branches are committed locally and never force-pushed. Do not make a private repository public just to obtain a protection feature.

Recommended rollout:

1. Apply the baseline to all repositories.
2. Pick one repository with a green CI history.
3. Require its existing check on the default branch.
4. Run for one week. If it blocks legitimate work, fix the workflow before expanding.
5. Expand to repositories with the same workflow and a green history.

## 7. CI and release

Use four levels, and do not pretend a lower level is a higher one.

| Level | What runs | When to use |
| --- | --- | --- |
| **Hygiene** | Required files exist; links resolve | Documentation-only or data repositories |
| **Syntax** | Compile, lint, type-check | Every code repository |
| **Test** | Unit and integration tests | Every library, service, and benchmark |
| **Delivery** | Build artifact, package, publish, deploy | Releases and deployed services |

Rules:

- Pin third-party actions to a commit SHA for repositories that matter. A tag can move.
- Set `permissions:` explicitly. Default to `contents: read`.
- Do not put `|| true` on a check you intend to require. That turns a gate into decoration.
- A release has a tag, a changelog entry, and a reproducible install command.
- Dependabot is on for repositories with dependency manifests. Group minor and patch updates to avoid PR noise.

## 8. Security

- `SECURITY.md` is inherited from [`aidless/.github`](https://github.com/aidless/.github). Do not open a public issue for a vulnerability.
- Enable private vulnerability reporting and Dependabot alerts on repositories that accept outside code.
- Never commit tokens, `.env` files, private keys, or customer data. If a secret is committed, rotate it first; deleting the commit is not enough.
- Use least-privilege `GITHUB_TOKEN` permissions in workflows.
- Every repository calls the shared `secret-scan` workflow (`.github/workflows/secret-scan.yml` in `aidless/.github`). It scans the pushed commit range, not the whole history, so existing test fixtures do not turn every push red.
- Install the local gate with `scripts/install-pre-push.sh`; it preserves any existing `pre-push` hook as `pre-push.local` and then runs gitleaks on the outgoing range.

## 9. Cadence

### Daily, 10 minutes

- Triage new issues in **Inbox**.
- Check **In Review** and unblock one item.
- Do not start a third item while two are in progress.

### Weekly, 30 minutes

- Move stale `needs-info` issues to a decision: accept, decline, or close.
- Review **Blocked** and name the external dependency.
- Check red CI on active repositories.
- Update the project's **Next** view.

### Monthly, 60 minutes

- Archive Done items.
- Review repository tiers. Archive one candidate if it is genuinely dead.
- Check open security alerts and dependency updates.
- Update the portfolio index if a repository changed tier.

### Quarterly, half a day

- Re-read this playbook and delete a rule that is not earning its cost.
- Review the label vocabulary. Remove labels nobody uses.
- Pick one repository for a quality pass: README, install path, tests, release.

## 10. Bootstrap record

The initial rollout on 2026-12-04 covered 174 non-archived, non-fork repositories:

- created `aidless/.github` with inherited issue forms, PR template, security, support, conduct, and this playbook;
- standardized the core label vocabulary across repositories;
- created the portfolio project and added open issues;
- applied the branch protection baseline to repositories without protection;
- audited CI coverage and recorded red or missing workflows instead of requiring nonexistent checks.

### Coverage at bootstrap

| Check | Result | Interpretation |
| --- | --- | --- |
| Branch protection | 152 / 174 | 22 private repositories return HTTP 403 on GitHub Free. The account stays on Free by decision (2026-12-04), so this gap is permanent, not pending an upgrade. |
| Local PR template | 46 / 174 | The other 128 inherit `.github/PULL_REQUEST_TEMPLATE.md`; this is effective coverage, not a gap. |
| Local issue-template directory | 51 / 174 | The other 123 inherit the default forms. A repository with any local `ISSUE_TEMPLATE` content opts out of all defaults, so check the override rather than assuming partial inheritance. |
| Workflow present | 146 / 174 | 28 repositories have no workflow; these are mostly data, documentation, or archived-in-place experiments. |
| Latest default-branch run | 129 green / 16 red / 28 none | Red is a triage input, not an automatic failure of the repository. |

The 22 private repositories are listed in [`aidless/aidless#12`](https://github.com/aidless/aidless/issues/12). The 16 red repositories are listed in [`aidless/aidless#11`](https://github.com/aidless/aidless/issues/11). The central `.github` repository is protected separately; it is not part of the 174-repository denominator.

Exceptions are recorded in the project and in the repository's own README. A future change to this playbook should update the bootstrap record only when it changes the operating model, not for every wording edit.
