#!/usr/bin/env python3
"""Validate the versioned SAP-C03 coverage snapshot using only the stdlib."""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {"domains.csv": 5, "services.csv": 105, "tasks.csv": 21, "skills.csv": 115}
STATUSES = {"not_started", "in_progress", "covered"}
SCENARIOS = {f"domain-{number}" for number in range(1, 6)}


def load_csv(filename: str) -> list[dict[str, str]]:
    with (ROOT / "coverage" / filename).open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


def require(condition: bool, message: str, errors: list[str]) -> None:
    if not condition:
        errors.append(message)


def main() -> int:
    errors: list[str] = []
    data = {filename: load_csv(filename) for filename in EXPECTED}
    for filename, count in EXPECTED.items():
        require(len(data[filename]) == count, f"{filename}: expected {count} rows, found {len(data[filename])}", errors)

    domains = data["domains.csv"]
    domain_ids = {row.get("domain_id", "") for row in domains}
    require(domain_ids == {f"D{number}" for number in range(1, 6)}, "domains.csv: domain IDs must be D1 through D5", errors)
    try:
        weights = [int(row["weight_percent"]) for row in domains]
        require(sum(weights) == 100, f"domain weights must total 100, found {sum(weights)}", errors)
    except (KeyError, ValueError):
        errors.append("domains.csv: every weight_percent must be an integer")

    checks = (
        ("services.csv", ("category", "service_or_feature"), False),
        ("tasks.csv", ("id",), True),
        ("skills.csv", ("id",), True),
    )
    for filename, key_fields, domain_scoped in checks:
        seen: set[tuple[str, ...]] = set()
        for index, row in enumerate(data[filename], start=2):
            key = tuple(row.get(field, "").strip() for field in key_fields)
            require(all(key), f"{filename}:{index}: missing identity field", errors)
            require(key not in seen, f"{filename}:{index}: duplicate row identity {key!r}", errors)
            seen.add(key)
            require(row.get("scenario_id") in SCENARIOS, f"{filename}:{index}: invalid scenario_id", errors)
            require(row.get("status") in STATUSES, f"{filename}:{index}: invalid status", errors)
            require(row.get("source", "").startswith("https://docs.aws.amazon.com/aws-certification/"), f"{filename}:{index}: missing official AWS source URL", errors)
            if domain_scoped:
                match = re.fullmatch(r"D([1-5])", row.get("domain_id", ""))
                require(match is not None, f"{filename}:{index}: invalid domain_id", errors)
                if match:
                    require(row.get("scenario_id") == f"domain-{match.group(1)}", f"{filename}:{index}: scenario does not match domain", errors)
            if filename == "services.csv":
                require(bool(row.get("category", "").strip()), f"{filename}:{index}: empty category", errors)
                require(bool(row.get("service_or_feature", "").strip()), f"{filename}:{index}: empty service or feature", errors)
                require(row.get("study_mode") in {"architecture-case", "comparison", "hands-on-candidate"}, f"{filename}:{index}: invalid study_mode", errors)
            else:
                require(bool(row.get("statement", "").strip()), f"{filename}:{index}: empty statement", errors)

    for row in domains:
        require(row.get("scenario_id") in SCENARIOS, f"domains.csv: invalid scenario for {row.get('domain_id')}", errors)
        require(row.get("source", "").startswith("https://docs.aws.amazon.com/aws-certification/"), f"domains.csv: missing source for {row.get('domain_id')}", errors)

    if errors:
        print("Coverage validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print("Coverage snapshot valid: 5 domains, 105 services/features, 21 tasks, 115 skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

