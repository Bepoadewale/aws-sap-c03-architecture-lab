# Domain 2: Security, Compliance, and Governance

## Case prompt

Northstar has acquired two companies and now needs a consistent multi-account model. Workforce access is federated, customers use the storefront, services need workload identities, and sensitive data must stay within approved boundaries. Auditors need to reconstruct changes and investigate security findings, including AI-assisted operations.

## Work to produce

- An account and organizational-unit model with guardrails, delegated administration, and controlled exceptions.
- A workforce, customer, and workload identity design, including short-lived access and least privilege.
- A data protection matrix for encryption at rest and in transit, key ownership, rotation, residency, and recovery.
- An audit and detection flow for organization activity, configuration drift, vulnerability findings, and AI activity.
- A threat model and compliance evidence map that separates implemented controls from legal conclusions.

## Acceptance questions

- How are cross-account access and external principals constrained and reviewed?
- Which resources use customer-managed keys, and what are the effects of key loss or policy changes?
- How are data perimeters, network paths, service access, and residency enforced?
- What human approvals and content controls apply to AI-driven actions?
- Can audit evidence be retained and queried without giving every workload access to it?

## Coverage links

Use Domain 2 rows in `coverage/tasks.csv` and `coverage/skills.csv`. Link control diagrams, policy reasoning, and threat-model evidence; do not describe a design as regulatory compliance certification.

