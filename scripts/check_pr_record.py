#!/usr/bin/env python3
"""Require a PR-numbered ticket, evidence record, and complete PR body."""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_PR_HEADINGS = (
    "## What changed",
    "## Verification report",
    "### Commands and outcomes",
    "### Relevant logs",
    "### Unverified behavior",
    "## Security and cost boundary",
)
REQUIRED_TICKET_HEADINGS = ("## Goal", "## Scope", "## Acceptance criteria", "## Risks and boundaries")
REQUIRED_EVIDENCE_HEADINGS = ("## Verification", "## Commands and outcomes", "## Relevant logs", "## Unverified behavior")


def has_headings(text: str, headings: tuple[str, ...]) -> list[str]:
    return [heading for heading in headings if heading not in text]


def main() -> int:
    raw_number = os.environ.get("PR_NUMBER", "")
    if not raw_number.isdigit():
        print("PR_NUMBER must be set to the pull request number.", file=sys.stderr)
        return 1
    number = int(raw_number)
    paths = {
        "ticket": ROOT / "docs" / "tickets" / f"ticket{number}.md",
        "evidence": ROOT / "docs" / "test" / f"test{number}.md",
    }
    errors: list[str] = []
    contents: dict[str, str] = {}
    for label, path in paths.items():
        if not path.is_file():
            errors.append(f"Missing {path.relative_to(ROOT)}")
        else:
            contents[label] = path.read_text(encoding="utf-8")

    if "ticket" in contents:
        missing = has_headings(contents["ticket"], REQUIRED_TICKET_HEADINGS)
        if missing:
            errors.append(f"ticket{number}.md is missing headings: {', '.join(missing)}")
        if not re.search(rf"(?m)^PR:\s*#{number}\s*$", contents["ticket"]):
            errors.append(f"ticket{number}.md must identify PR #{number}")
    if "evidence" in contents:
        missing = has_headings(contents["evidence"], REQUIRED_EVIDENCE_HEADINGS)
        if missing:
            errors.append(f"test{number}.md is missing headings: {', '.join(missing)}")
        if not re.search(rf"(?m)^PR:\s*#{number}\s*$", contents["evidence"]):
            errors.append(f"test{number}.md must identify PR #{number}")

    body = os.environ.get("PR_BODY", "")
    missing = has_headings(body, REQUIRED_PR_HEADINGS)
    if missing:
        errors.append(f"PR body is missing headings: {', '.join(missing)}")

    if errors:
        print("PR record validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"PR #{number} has its ticket, evidence record, and required body sections.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

