# Domain 5: Operational Excellence and Automation

## Case prompt

Northstar's teams deploy independently, but rollback and incident evidence vary between accounts. Operators need useful service-level indicators, safe automation, capacity signals, and repeatable infrastructure changes across environments.

## Work to produce

- A multi-account infrastructure delivery design with review, policy checks, artifact integrity, promotion, and rollback.
- A telemetry plan for metrics, logs, traces, synthetic user journeys, and AI workload behavior.
- Service-level indicators and objectives with alert conditions and owner actions.
- Operational runbooks and automated remediations with approvals, rate limits, idempotency, and stop conditions.
- A capacity and quota plan for seasonal scaling and operational readiness.

## Acceptance questions

- How does a change move from source to production, and what evidence gates promotion?
- Which signals show customer impact instead of simply resource health?
- How can automation act quickly without making an incident worse?
- How are account-level logs aggregated and retained with least privilege?
- How are model and agent quality, latency, and failures monitored separately from infrastructure metrics?

## Coverage links

Use Domain 5 rows in `coverage/tasks.csv` and `coverage/skills.csv`. Include a rollback or remediation walkthrough and distinguish a proposed pipeline from one actually executed.

