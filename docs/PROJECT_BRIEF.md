# Project brief

## Objective

Build a coherent, evidence-backed preparation project for the AWS Certified Solutions Architect – Professional SAP-C03 exam. The work should demonstrate the candidate's reasoning across architecture, security, cost, resilience, migration, and operations instead of presenting a disconnected list of service tutorials.

## Case company: Northstar Outfitters

Northstar is a fictional international retailer modernizing a customer storefront, order processing, analytics, and internal operations. It has two acquired businesses, a small data center, strict customer-data boundaries, seasonal traffic spikes, and teams with different operational maturity. The case is intentionally broad enough to revisit the same design from each exam domain.

## Starting requirements

- Serve a global storefront with reliable web and API access during seasonal peaks.
- Accept orders durably, prevent duplicate order processing, and isolate failures between checkout and downstream fulfillment.
- Keep customer identity and payment-related data protected, auditable, and limited to approved regions.
- Share selected analytics data between business units without giving broad access to source data.
- Connect the remaining data center during a staged migration and keep a recovery path available.
- Provide multi-account guardrails, traceable deployments, cost attribution, and useful operational signals.
- Compare designs using explicit availability, recovery, latency, security, and cost requirements. Values not supplied by the case must be recorded as assumptions, not silently invented as business facts.

## Deliverables

1. Five domain case records and their coverage links.
2. An architecture decision record (ADR) for each material choice, including at least one viable alternative and why it was rejected.
3. Evidence for each completed skill: a design, calculation, diagram, bounded lab result, or comparison with a source.
4. A final portfolio report that labels evidence as design-only, simulated, or observed in AWS and includes limitations.

## Completion standard

Coverage is complete only when every domain task and skill has evidence linked from its scenario or lab, and every in-scope service/feature has been deliberately considered in at least one design or comparison. Merely appearing in the CSV does not count as study evidence. Keep progress statuses honest and retain unresolved questions.

