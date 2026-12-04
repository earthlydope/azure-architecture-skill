# Views catalogue: which diagrams to draw and what each must show

Each view answers one question for one audience. A view is **complete** when every item in its "must show" list is present or explicitly marked "not applicable, because…". Depth expectations per level are in `review-checklists.md`.

## Table of contents
1. Context (L0)
2. Business–technology (L1)
3. Solution / logical (L2)
4. Integration and event flow
5. Data architecture and lifecycle
6. Deployment / physical
7. Networking
8. Identity and access
9. Security (defence in depth)
10. AI security
11. Governance
12. Resilience and disaster recovery
13. Operations and DevSecOps
14. Choosing the set

## 1. Context (L0)
Question: what is inside the boundary and what crosses it? Audience: everyone.
Must show: the system as one box; every external system, organisation and user group; each crossing labelled with what flows and in which direction; trust and ownership boundaries (customer tenant, supplier tenant, third parties); read-only versus read-write.

## 2. Business–technology (L1)
Question: which outcomes does each capability serve? Audience: business evaluators.
Must show: outcomes and measures, the value stream (stages), per stage the capability, who uses it, the business events, the technology, and one worked example.

## 3. Solution / logical (L2)
Question: which building blocks exist and how do they talk? Audience: technical evaluators.
Must show: sources, ingestion, backbone, processing, stores, services, user experience, partners, platform services; flow numbers with a short data-flow key; ownership colour (customer, supplier, Microsoft, third party); which hosting region.
Keep to about 30 icons; push detail to L3 pages.

## 4. Integration and event flow
Question: how does one real event move end to end, and how long does each step take?
Must show: a named scenario; each hop with protocol, format, schema and timing budget; ordering keys and idempotency; retries, dead-letter and replay; where a human decides; where the loop closes; total latency against the requirement.

## 5. Data architecture and lifecycle
Question: where is data stored, classified, retained, governed and deleted?
Must show: data domains and the system of record for each; classification (for example OFFICIAL, personal data); hot, warm and cold stores; retention periods; lineage and catalogue; encryption (platform or customer-managed keys); who can read what; deletion and export at contract end; data residency.

## 6. Deployment / physical
Question: which resources run it, at which SKU, where?
Must show: subscriptions and resource groups; each resource with SKU or tier, capacity, zone redundancy and region; scaling rules; managed identities; the IaC that builds it.

## 7. Networking
Question: how does traffic get in, move around and get out, privately?
Must show: hub and spoke (or Virtual WAN) with address spaces; subnets with purpose, size and delegation; NSGs and route tables; private endpoints and Private DNS zones (and DNS Private Resolver for hybrid); ingress path (DDoS, WAF, API gateway) with ports and TLS; egress path (Firewall allow-list or NAT) with destinations; hybrid links (VPN or ExpressRoute) with resilience; PaaS services that cannot be private and how they are protected; the standby region's network.

## 8. Identity and access
Question: who and what signs in, where, and with what rights?
Must show: tenants and their owners; how external users sign in (B2B guest, cross-tenant access settings, external ID); Conditional Access policies by user group; MFA strength; PIM for administrators; break-glass accounts; managed and workload identities for every service-to-service call (no secrets); a role matrix (persona × capability × environment).

## 9. Security (defence in depth)
Question: what protects each layer, and how is an attack detected and answered?
Must show: controls per layer (identity, network, compute, application, data, monitoring); key management; vulnerability and posture management; logging to the SIEM and the incident path to the customer's SOC with notification times; mapping to a benchmark (Microsoft cloud security benchmark, NCSC Cloud Security Principles, customer policies).

## 10. AI security
Question: what AI assets exist, what can go wrong, and what stops it?
Must show: AI asset inventory (models, data sets, prompts, agents, tools, endpoints); trust boundaries around models and tools; threat list mapped to OWASP Top 10 for LLM applications and MITRE ATLAS (or OWASP ML Top 10 for classical ML); controls (content safety and prompt shields, grounding, least-privilege tools, human approval, rate limits, logging); evaluation and red-team evidence; monitoring for drift and abuse; data residency of inference. See `ai-security.md`.

## 11. Governance
Question: how is the estate kept compliant, affordable and well run?
Must show: management groups and subscriptions; Azure Policy assignments (regions, SKUs, diagnostics, encryption, public access denied); tagging; cost budgets and alerts; data governance (catalogue, lineage, glossary, stewards); AI governance (model register, approvals, change control); change and release governance; who approves what.

## 12. Resilience and disaster recovery
Question: what happens when a zone or a region fails, and how fast do we recover?
Must show: zone and region placement per component; RTO and RPO per component and end to end; replication method per store; what is **not** replicated and the workaround; failover sequence and who triggers it; DNS and certificate handling; backup and restore; test frequency and last test.

## 13. Operations and DevSecOps
Question: how is it run, changed and kept healthy?
Must show: monitoring signals and service-level objectives; alert routing and on-call; runbooks; release path (environments, approvals, tests, contract and replay checks for events); supply chain (repo, build, scan, sign, SBOM, deploy with workload identity federation); infrastructure as code and drift detection; capacity and cost reviews.

## 14. Choosing the set

| Situation | Minimum views |
|---|---|
| Tender with a page limit | L2 (or one-page summary), networking, security, AI security if AI is used, resilience; others as appendices if allowed |
| Design authority review | All thirteen |
| Security review | Context, networking, identity, security, AI security, governance |
| Data platform | L2, integration, data lifecycle, governance, resilience |

Record which views were left out and why, so a reviewer does not assume they were forgotten.
