# Ticket 1: Bootstrap the SAP-C03 Architecture Lab

PR: #1

## Goal

Create a public, maintainable study repository that maps one coherent architecture case to the official SAP-C03 domains, services/features, tasks, and skills, with the PR evidence conventions required for future work.

## Scope

- Add the Northstar Outfitters project brief, reference architecture, stage-based learning path, cost/safety boundaries, and five domain scenarios.
- Capture the AWS exam scope as a dated, sourced CSV snapshot.
- Add deterministic coverage and PR-record checks, pinned GitHub Actions, and contribution guidance.
- Create no AWS resources and make no claims of completed study or hands-on work.

## Acceptance criteria

- The inventory contains 5 domains, 105 service/feature entries, 21 tasks, and 115 skills from official AWS pages.
- Every inventory entry links to a valid scenario and official source; initial statuses are `not_started`.
- CI checks coverage data and requires PR-numbered ticket/evidence files plus standard PR body sections.
- The project explains evidence labels, cost boundaries, scope refresh, and how to progress stage by stage.

## Risks and boundaries

- AWS exam scope can change; the snapshot has a capture date and documented refresh process.
- This bootstrap does not provision AWS, use credentials, or incur AWS charges.
- Coverage metadata is not evidence of study completion; evidence must be linked before status changes.

