# Domain 4: Resilience, Migration, and Business Continuity

## Case prompt

Northstar must migrate systems from its data center and acquired businesses without a risky all-at-once cutover. Its order platform has defined recovery needs, analytics can tolerate a different recovery point, and leadership wants a tested plan for regional and ransomware events.

## Work to produce

- A dependency inventory and migration-wave plan with rehost, replatform, refactor, retire, and retain decisions.
- A hybrid connectivity and replication design with cutover, rollback, and data-consistency controls.
- A recovery matrix with business impact, RTO, RPO, recovery pattern, estimated cost, and test method per workload.
- Backup, cross-account protection, immutability, restore, and failover runbooks.
- A failure exercise plan with safe hypotheses, blast-radius limits, and success criteria.

## Acceptance questions

- Which failure modes are handled by redundancy, which by restore, and which need operator action?
- How are recovery targets measured and validated rather than assumed?
- How can migration avoid split-brain writes and preserve rollback options?
- How are backups protected from compromised production credentials and accidental deletion?
- What is the business and cost impact of warm standby versus pilot light or backup-and-restore?

## Coverage links

Use Domain 4 rows in `coverage/tasks.csv` and `coverage/skills.csv`. Mark RTO/RPO as observed only when measured; targets in a design are not test results.

