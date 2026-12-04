#!/usr/bin/env python3
"""Validate the inherited community-health defaults in this repository.

The checks are deliberately about structure, not wording: a missing form field,
a malformed YAML file, or a disabled blank-issue switch is a silent failure that
GitHub will not report. The script exits non-zero on the first category of
failure and prints every problem it found.
"""

from __future__ import annotations

import argparse
import shutil
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/PULL_REQUEST_TEMPLATE.md",
    "README.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "SUPPORT.md",
    "CODE_OF_CONDUCT.md",
    "GITHUB_PLAYBOOK.md",
]

ISSUE_FORM_KEYS = {"name", "description", "body"}
BODY_ITEM_TYPES = {
    "markdown",
    "textarea",
    "input",
    "checkboxes",
    "dropdown",
    "upload",
}
PR_SECTIONS = [
    "## What changed",
    "## Why",
    "## How I verified it",
    "## Risk and rollback",
]


def load_yaml(path: Path) -> object:
    with path.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def check_required(root: Path, errors: list[str]) -> None:
    for relative in REQUIRED:
        if not (root / relative).is_file():
            errors.append(f"missing required file: {relative}")


def check_issue_forms(root: Path, errors: list[str]) -> None:
    template_dir = root / ".github" / "ISSUE_TEMPLATE"
    for path in sorted(template_dir.glob("*.yml")):
        if path.name == "config.yml":
            continue
        try:
            data = load_yaml(path)
        except yaml.YAMLError as exc:
            errors.append(f"{path.relative_to(root)}: invalid YAML: {exc}")
            continue
        if not isinstance(data, dict):
            errors.append(f"{path.relative_to(root)}: top level must be a mapping")
            continue
        missing = ISSUE_FORM_KEYS - set(data)
        if missing:
            errors.append(f"{path.relative_to(root)}: missing keys {sorted(missing)}")
        labels = data.get("labels")
        if labels is not None and not isinstance(labels, list):
            errors.append(f"{path.relative_to(root)}: labels must be a list")
        body = data.get("body")
        if not isinstance(body, list) or not body:
            errors.append(f"{path.relative_to(root)}: body must be a non-empty list")
            continue
        for index, item in enumerate(body):
            if not isinstance(item, dict):
                errors.append(f"{path.relative_to(root)}: body[{index}] must be a mapping")
                continue
            item_type = item.get("type")
            if item_type not in BODY_ITEM_TYPES:
                errors.append(
                    f"{path.relative_to(root)}: body[{index}] has unsupported type {item_type!r}"
                )
            if item_type != "markdown" and not item.get("id"):
                errors.append(f"{path.relative_to(root)}: body[{index}] needs an id")


def check_config(root: Path, errors: list[str]) -> None:
    path = root / ".github" / "ISSUE_TEMPLATE" / "config.yml"
    try:
        data = load_yaml(path)
    except yaml.YAMLError as exc:
        errors.append(f"{path.relative_to(root)}: invalid YAML: {exc}")
        return
    if not isinstance(data, dict):
        errors.append(f"{path.relative_to(root)}: top level must be a mapping")
        return
    if data.get("blank_issues_enabled") is not False:
        errors.append("config.yml: blank_issues_enabled must be false")
    links = data.get("contact_links")
    if not isinstance(links, list) or not links:
        errors.append("config.yml: contact_links must be a non-empty list")


def check_pr_template(root: Path, errors: list[str]) -> None:
    path = root / ".github" / "PULL_REQUEST_TEMPLATE.md"
    if not path.is_file():
        return
    text = path.read_text(encoding="utf-8")
    for section in PR_SECTIONS:
        if section not in text:
            errors.append(f"PULL_REQUEST_TEMPLATE.md: missing section {section!r}")


def check_workflows(root: Path, errors: list[str]) -> None:
    workflow_dir = root / ".github" / "workflows"
    if not workflow_dir.is_dir():
        return
    for path in sorted(workflow_dir.glob("*.yml")) + sorted(workflow_dir.glob("*.yaml")):
        try:
            data = load_yaml(path)
        except yaml.YAMLError as exc:
            errors.append(f"{path.relative_to(root)}: invalid YAML: {exc}")
            continue
        if not isinstance(data, dict):
            errors.append(f"{path.relative_to(root)}: top level must be a mapping")
            continue
        if "jobs" not in data:
            errors.append(f"{path.relative_to(root)}: missing jobs")
        text = path.read_text(encoding="utf-8")
        if "|| true" in text:
            errors.append(f"{path.relative_to(root)}: contains '|| true', which hides failures")


def run_checks(root: Path) -> list[str]:
    errors: list[str] = []
    check_required(root, errors)
    check_issue_forms(root, errors)
    check_config(root, errors)
    check_pr_template(root, errors)
    check_workflows(root, errors)
    return errors


def selftest() -> int:
    """Prove the validator can fail: remove one required file in a copy."""
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / "repo"
        shutil.copytree(ROOT, copy)
        (copy / "SECURITY.md").unlink()
        errors = run_checks(copy)
        if not errors:
            print("SELFTEST FAIL: removing SECURITY.md did not produce an error", file=sys.stderr)
            return 1
        print(f"SELFTEST PASS: removing SECURITY.md produced {len(errors)} error(s)")
        return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--selftest", action="store_true", help="prove the gate can go red")
    args = parser.parse_args()

    if args.selftest:
        return selftest()

    errors = run_checks(ROOT)
    if errors:
        print(f"FAIL: {len(errors)} problem(s)", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print(f"PASS: {len(REQUIRED)} required files and all issue forms validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
