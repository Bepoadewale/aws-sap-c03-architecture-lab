# Learning path

Progress by stages. Move forward when the listed evidence exists; do not use elapsed time as a completion signal.

## Stage 0: Establish the baseline

- Read the official SAP-C03 guide and record the exam domain weights.
- Review the 105-service, 21-task, and 115-skill snapshot in `coverage/`.
- Mark confidence for each domain in a private study note; do not change project coverage statuses yet.
- Confirm the Northstar requirements and list assumptions that need clarification.

**Exit evidence:** a short baseline note and an assumptions register.

## Stage 1: Build the shared architecture

- Revise the reference diagram and identify account, network, identity, data, application, and operations boundaries.
- Create ADRs for core decisions, with alternatives and trade-offs.
- Distinguish requirements from assumptions and identify conflicting requirements.

**Exit evidence:** reviewed diagram, assumptions register, and decision records that can be reused across all domains.

## Stage 2: Complete the five domain cases

- Work through Domains 1–5 in the exam guide order or by weakest baseline area.
- Answer each domain scenario without looking at a proposed solution first.
- Use official task and skill IDs to record gaps; link evidence before changing a status to `covered`.

**Exit evidence:** one reviewed case report per domain and mapped evidence for its task and skill statements.

## Stage 3: Add bounded exercises

- Start with architecture comparisons and cost calculations that need no AWS account.
- Add local or simulated exercises where they demonstrate a real decision or failure mode.
- Add live AWS labs only when they materially improve the evidence. Every live lab needs a cost estimate, a narrow resource list, a time limit, and a cleanup plan before launch.

**Exit evidence:** each lab has a record distinguishing design-only, simulated, and AWS-observed results.

## Stage 4: Test resilience and operations

- Exercise failure, recovery, rollback, backup, and restore assumptions in bounded scenarios.
- Record measured RTO/RPO only when actually observed; otherwise state the target and design reasoning.
- Review monitoring, alerting, automation, and incident response for safety and operator visibility.

**Exit evidence:** a recovery runbook, test record, operations plan, and unresolved-risk list.

## Stage 5: Close coverage and publish the portfolio report

- Reconcile every CSV row against linked evidence; do not mark an item covered based on a service mention alone.
- Complete timed mixed-domain practice and review incorrect reasoning against the official guide.
- Publish a concise report with architecture artifacts, evidence links, cost boundaries, and limitations.

**Exit evidence:** all official task and skill rows are linked to evidence, all in-scope services/features have a considered design or comparison, and the portfolio report clearly labels what was and was not run.

