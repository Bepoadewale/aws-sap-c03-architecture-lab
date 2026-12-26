# Northstar reference architecture

This is a working case architecture for study. It is not deployed infrastructure, and the diagram is a starting hypothesis to challenge as requirements change.

```mermaid
flowchart LR
    Customer[Customers and store operators] --> DNS[Global DNS and traffic policy]
    DNS --> Edge[Edge caching and web protection]
    Edge --> Front[Storefront and API entry]
    Front --> Identity[Customer identity]
    Front --> Orders[Order service]
    Orders --> Queue[Durable order events]
    Queue --> Workers[Fulfillment and notification workers]
    Orders --> OrderDB[(Transactional order store)]
    Workers --> OrderDB
    Orders --> Secrets[Secrets and key management]
    Queue --> Events[Event routing and workflow orchestration]
    Events --> Analytics[Streaming and batch ingestion]
    Analytics --> Lake[(Governed data lake)]
    Lake --> BI[Analytics and reporting]
    Lake --> AI[Approved AI-assisted workflows]

    subgraph Org[Multi-account governance boundary]
      IdentityCenter[Workforce identity and account access]
      Guardrails[Organization policies and configuration]
      Audit[Central audit and security findings]
      Deploy[Multi-account delivery pipeline]
    end
    Deploy --> Front
    Deploy --> Orders
    Guardrails -. govern .-> Front
    Guardrails -. govern .-> Orders
    Audit -. observe .-> Org

    OnPrem[Acquired company and data center] <--> Hybrid[Redundant hybrid connectivity]
    Hybrid <--> Migration[Migration waves and replication]
    Migration --> Orders
    Migration --> Lake
```

## Design questions to resolve

- Which parts need multi-Region recovery, and which should recover from backups? State recovery time objective (RTO), recovery point objective (RPO), and cost for each.
- Which order state is authoritative? Define idempotency keys, ordering boundaries, retry behavior, and duplicate handling.
- Which data can be pooled, and which needs tenant-specific accounts, keys, or storage?
- How are customer identities separated from workforce identities? Which services receive short-lived workload credentials?
- Which traffic paths cross Availability Zones or Regions, and how do those paths affect latency and transfer cost?
- What are the organization-wide guardrails, exceptions, audit records, and deployment rollback conditions?
- Which services should be managed services, and which operating burden is Northstar prepared to own?

## Evidence boundary

Use this diagram for architecture exercises. Mark a component as hands-on only after a lab record states its test method, cost assumptions, cleanup steps, and observed result. A proposed arrow or service name is not proof of implementation.

