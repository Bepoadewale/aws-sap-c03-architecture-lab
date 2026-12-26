# Repository guidance

- Keep the project focused on SAP-C03 preparation through the Northstar Outfitters case. Distinguish proposed designs, simulated evidence, and real AWS execution.
- Treat `coverage/*.csv` as the official-scope snapshot. Preserve source URLs and IDs; update `docs/SCOPE_MAINTENANCE.md` when refreshing it.
- Do not claim a service, task, skill, lab, or acceptance target is complete without linked evidence.
- Do not create AWS resources as part of routine repo changes. Any live lab needs an explicit bounded resource list, cost estimate, and cleanup steps before launch.
- Use PRs; do not push directly to `main`. Every PR needs `docs/tickets/ticket<N>.md` and `docs/test/test<N>.md`, with the PR number matching both filenames.
- Keep PR bodies and evidence factual: exact checks run, outcomes, useful failure details, and unverified behavior.
- Never commit credentials, account identifiers, private learner data, or generated AWS state. Do not delete user data or cloud resources without explicit approval.

