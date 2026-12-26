# Domain 1: Architecture Design and Implementation Built for the Cloud

## Case prompt

Northstar's seasonal sale has outgrown its single-region storefront. Order events can be delivered more than once, the acquired companies use different systems, and analytics teams need fresh data without overloading the transactional database. Design a target architecture and a safe migration path that meet stated latency, availability, security, and growth requirements.

## Work to produce

- A component and data-flow diagram, including synchronous and asynchronous boundaries.
- A workload decision matrix for compute, containers, databases, messaging, analytics, and AI integration.
- A network and hybrid connectivity design with DNS, ingress, segmentation, and failure paths.
- An event contract defining idempotency, ordering, retries, dead-letter handling, and replay.
- ADRs showing alternatives, assumptions, and operational trade-offs.

## Acceptance questions

- Can a checkout succeed if fulfillment is temporarily unavailable, and how is duplicate work prevented?
- Which database fits each access pattern and consistency requirement? What changes at seasonal peak?
- How does the design support tenant boundaries, edge latency, hybrid dependencies, and data sharing?
- What is the AI integration boundary, and how are retrieval, identity, and output controls handled?
- Which choices are global, and which should remain Region-local?

## Coverage links

Use Domain 1 rows in `coverage/tasks.csv` and `coverage/skills.csv`; service and feature entries map to their primary scenario in `coverage/services.csv`. Record evidence in a linked ADR or lab record before setting a row to `covered`.

