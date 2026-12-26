# Contributing

## Pull request flow

1. Branch from `main` and open a draft PR early when the change is substantial.
2. Use a conventional title such as `docs: add resilience case evidence` or `feat: add coverage validator`.
3. Add `docs/tickets/ticket<N>.md` and `docs/test/test<N>.md`, where `<N>` is the PR number. The CI check verifies both files and the required PR body sections.
4. Keep the ticket focused on the intended change and acceptance criteria. Record exact verification commands and outcomes in the evidence file; include relevant logs or links and identify anything not verified.
5. Update the PR body with the change summary, verification report, relevant logs, unverified behavior, and security/cost boundary.
6. Wait for required CI checks before merging. Do not push directly to `main`.

The first PR uses `ticket1.md` and `test1.md`. These records describe this repository bootstrap and its CI results.

## Exam coverage edits

- Preserve official identifiers and source links in `coverage/`.
- Keep each row's scenario mapping valid and its status honest (`not_started`, `in_progress`, or `covered`).
- For `covered`, provide a direct evidence link in the relevant scenario or lab record.
- Update the snapshot date and the expected counts together when AWS changes its exam guide. Review the whole affected category/domain rather than patching only the first changed row.

## Optional AWS labs

No live AWS resources are required to contribute. Before a lab is launched, its record must state the services and regions, expected cost and assumptions, duration, access boundary, and cleanup procedure. Mark whether results are architecture-only, simulated, or observed in AWS. Never put credentials or sensitive account data in the repository.

