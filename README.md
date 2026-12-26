# AWS SAP-C03 Architecture Lab

A stage-by-stage study and architecture case project for the AWS Certified Solutions Architect – Professional (SAP-C03) exam. It uses one fictional global retailer to connect exam topics to real design decisions, trade-offs, and bounded exercises.

## What this project is

- A traceable coverage map for every AWS service or feature, task, and skill in the official exam outline snapshot dated 26 December 2026.
- Five connected architecture cases, one for each exam domain, built around the fictional Northstar Outfitters retailer.
- A path from architecture reasoning to optional, bounded hands-on labs. This repository setup creates no AWS resources.
- A PR process that records the change in a numbered ticket and its verification evidence.

The coverage files describe the official scope, not completed study. Every item starts as `not_started`; change it only when the linked evidence meets the acceptance criteria.

## Exam coverage

| Domain | Weight | Coverage |
|---|---:|---:|
| Architecture Design and Implementation Built for the Cloud | 25% | [Scenario](docs/scenarios/domain-1-architecture.md) |
| Security, Compliance, and Governance | 25% | [Scenario](docs/scenarios/domain-2-security.md) |
| Cost-Optimized Architecture Design | 15% | [Scenario](docs/scenarios/domain-3-cost.md) |
| Resilience, Migration, and Business Continuity | 15% | [Scenario](docs/scenarios/domain-4-resilience.md) |
| Operational Excellence and Automation | 20% | [Scenario](docs/scenarios/domain-5-operations.md) |

The snapshot contains 105 in-scope service/feature entries, 21 task statements, and 115 skill statements. AWS describes its service list as non-exhaustive and subject to change; see [scope maintenance](docs/SCOPE_MAINTENANCE.md).

## Start here

1. Read the [project brief](docs/PROJECT_BRIEF.md) and [reference architecture](docs/ARCHITECTURE.md).
2. Follow the [learning path](docs/LEARNING_PATH.md) in order; it uses stages rather than calendar deadlines.
3. Work through the five domain scenarios and update `coverage/` only when evidence exists.
4. Use the [lab template](docs/labs/LAB_TEMPLATE.md) for exercises. Live AWS work is optional and needs a bounded cost and cleanup plan first.
5. Follow [CONTRIBUTING.md](CONTRIBUTING.md) for changes and evidence requirements.

## Repository map

- `coverage/`: official domain, service, task, and skill inventories with progress status.
- `docs/scenarios/`: case prompts and evidence targets for all five exam domains.
- `docs/labs/`: lab conventions and a reusable exercise template.
- `scripts/`: deterministic checks for coverage data and PR records.
- `docs/tickets/` and `docs/test/`: PR-numbered scope and verification records.

## Sources

- [AWS SAP-C03 exam guide](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.html)
- [AWS in-scope services and features](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/sap-03-in-scope-services.html)

