# Contributing

## Before you start

- Search existing issues and pull requests first.
- For a bug, include a minimal reproduction, the exact commit or version, and the shortest relevant log.
- For a feature, state the problem and the acceptance test before proposing an implementation.
- For a security issue, follow [`SECURITY.md`](SECURITY.md); do not open a public issue.

## The workflow

1. **Issue** — describe the problem and the expected result. One issue should have one testable outcome.
2. **Triage** — a maintainer adds a priority (`P0`/`P1`/`P2`), removes `needs-info` when the report is reproducible, and moves the item to **Todo** only when it is ready to start.
3. **Branch** — use a short descriptive name, for example `fix/eval-timeout` or `feat/export-csv`.
4. **Pull request** — keep the diff focused. Fill in what changed, why, how it was verified, and how to roll it back.
5. **Review** — a reviewer checks correctness, tests, and scope. Resolve every conversation before merge.
6. **Merge** — squash merge by default. Delete the branch after merge.

## Definition of done

- The change has a test that fails without it, or a documented reason why a test is not practical.
- The exact verification command and output are in the PR.
- User-facing behavior, flags, and interfaces are documented.
- No secrets, credentials, or personal data are in the diff or logs.
- CI is green, or the exception is stated and accepted by a maintainer.

## Commit messages

Use the imperative mood and a short scope when useful:

```text
fix(eval): retry transient API failures
docs: document the release checklist
chore(ci): pin actions to commit SHAs
```

## Review standard

Review the change, not the author. Blocking comments must name a concrete failure mode, a missing test, or a violated constraint. Style preferences that are not enforced by tooling are non-blocking.
