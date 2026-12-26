# Cost and safety boundaries

## Current repository state

This project setup creates no AWS resources, does not need AWS credentials, and incurs no AWS service charges. The repo's coverage checks use only Python's standard library.

## Before any live lab

Add a lab record that specifies:

- The exact services, Regions, resource types, and access needed.
- A cost estimate, pricing assumptions, expected runtime, and any uncertainty.
- A budget alert or other suitable spend guard where available.
- Data classification and the reason any real data is needed. Prefer synthetic data.
- A cleanup procedure and a way to confirm the resources were removed.
- What result the lab can prove and what it cannot prove.

Do not store access keys, session tokens, account identifiers, or personal data in Git. Do not launch live infrastructure as an incidental part of documentation or CI. A live lab requires an explicit user instruction for the specific lab and resource scope.

## Evidence labels

- **Design-only:** reasoning and documented architecture; no execution claimed.
- **Simulated:** a local or mocked exercise; no AWS behavior claimed.
- **AWS-observed:** executed against AWS, with date, Region, setup, relevant logs, and cleanup evidence recorded.

