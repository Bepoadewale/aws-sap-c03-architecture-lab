# Domain 3: Cost-Optimized Architecture Design

## Case prompt

Northstar's transaction volume varies sharply by season. Teams cannot explain which business unit drives data-transfer, analytics, storage, and AI costs. Leadership wants predictable unit economics without weakening availability or security requirements.

## Work to produce

- A cost model with workload assumptions, major service drivers, data transfer, and regional effects.
- A tagging, account allocation, chargeback/showback, budget, and anomaly response design.
- An optimization proposal for compute purchases and scaling, storage tiers, databases, observability, and AI inference.
- A comparison that identifies cost reductions and the reliability, performance, or operational trade-offs they introduce.

## Acceptance questions

- Which cost is fixed, usage-based, commitment-based, or driven by network topology?
- Where do caching, placement, private connectivity, batching, or regional processing change total cost?
- What measurement would trigger rightsizing or a service-tier change?
- How will the organization distinguish useful commitments from stranded spend?
- What do unit costs look like under normal, peak, and multi-Region recovery operation?

## Coverage links

Use Domain 3 rows in `coverage/tasks.csv` and `coverage/skills.csv`. Record assumptions and price-source dates in calculations; avoid presenting an estimate as an AWS bill.

