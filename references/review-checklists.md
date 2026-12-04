# Review checklists: completeness, correctness, depth

Use these after drawing, and before any document leaves the team. Record every "no" in the gap register with a severity and a fix.

## Table of contents
1. Completeness
2. Correctness
3. Technical depth (what "enough" means per level)
4. Readability
5. Severity guide

## 1. Completeness

### 1.1 Well-Architected pillars (https://learn.microsoft.com/azure/well-architected/)
- **Reliability:** zone redundancy per component; region strategy; RTO/RPO per component and end to end; health probes; retries and circuit breakers; dependency failure modes; tested failover.
- **Security:** identity for every caller; network isolation; data protection in transit and at rest; key management; threat detection and response; supply chain.
- **Cost optimisation:** sizing basis; reservations and savings plans; scale-to-zero where possible; budgets and alerts; cost of the standby region.
- **Operational excellence:** infrastructure as code; deployment safety (rings, approvals, rollback); monitoring and alerting tied to objectives; runbooks; on-call.
- **Performance efficiency:** throughput and latency targets with the sizing that meets them (partitions, throughput units, vCores, capacity units); load testing plan.

### 1.2 Cloud Adoption Framework landing-zone design areas
Billing and tenant; identity and access; resource organisation (management groups, subscriptions, naming, tagging); network topology and connectivity; security; management (monitoring, backup); governance (policy, cost); platform automation and DevOps.

### 1.3 The views
Each view in `views-catalogue.md` is present, or left out with a reason.

### 1.4 Requirements trace
Every non-functional requirement (latency, availability, recovery, retention, security, accessibility, residency) maps to a component and a measure. Every functional capability on the requirement list maps to a component. Anything not covered is in the gap register.

### 1.5 Lifecycle
Build, migration or onboarding, run, change, exit (data export, handover, deletion) are all addressed.

## 2. Correctness

- **Currency:** every service, feature and SKU has a dated row in the service register; no "Unknown" left unflagged; no retired or retiring item without a plan; current names only.
- **Regions:** every service and feature is available in the target regions (and zones where zone redundancy is claimed).
- **Limits:** the design respects documented limits: for example a service without private link cannot be drawn behind a private endpoint; timeouts, message sizes, partition counts, connection limits, capacity throttling.
- **Network logic:** every private endpoint has a matching Private DNS zone and resolution path; nothing is reachable that the text says is private; egress allow-list covers every external dependency; hybrid routing is symmetric.
- **Identity logic:** each service-to-service call names its identity and role; external user sign-in works across tenants as drawn; no shared keys where Entra authentication is supported.
- **Numbers add up:** latency budget sums to less than the target; RTO/RPO per component support the end-to-end claim; storage and retention match volumes; the cost estimate includes every drawn component (including the standby region).
- **Words match pictures:** `consistency_check.py` reports no unexplained component and no undrawn service.
- **Claims have evidence:** certifications, SLAs, "generally available", "UK-only" and similar statements each have a source in the register or fact register.

## 3. Technical depth: what "enough" means

| Level | Enough detail means |
|---|---|
| L0 / L1 | Names, owners, directions, business events |
| L2 | Every building block with its role; ownership; region; flow numbers; platform services |
| L3 networking | Address spaces and subnet sizes; NSG intent; private endpoints and DNS zones; ingress and egress with ports; hybrid link type and resilience |
| L3 identity | Tenants; sign-in path for each user group; Conditional Access intent; PIM; managed identity per service; role matrix |
| L3 security | Control per layer; benchmark mapping; SIEM and incident path with notification time |
| L3 data | System of record per domain; classification; retention; encryption keys; lineage; deletion |
| L3 deployment | SKU/tier, capacity, zone setting, scaling rule, region per resource |
| L3 resilience | Per-component RTO/RPO and replication method; failover steps; test schedule |
| L3 AI | Asset inventory; threats with framework IDs; controls; evaluation; human oversight; monitoring |

A design is too shallow when a reviewer must ask "which tier?", "how does it authenticate?", "what happens if UK South is down?" or "where is that number from?" and the pages cannot answer.

## 4. Readability (see `diagram-standards.md`)
- Title states the answer; subtitle gives scope.
- No more than about 30 icons; text at the minimum size; legend and footer present.
- Trust boundaries drawn and labelled; one name per component across pages.
- `drawio_lint.py` reports no high findings.

## 5. Severity guide

| Severity | Meaning | Examples |
|---|---|---|
| High | Could cost marks, fail a pass/fail test, or make the design not work | Claiming GA for a preview feature; a "private" path that cannot be private; RTO claim the design cannot meet; component in words but not in pictures for a scored answer |
| Medium | A knowledgeable reviewer will ask about it; weakens confidence | Missing SKU or zone setting; no DNS resolution path for hybrid; no supply-chain controls shown |
| Low | Polish | Inconsistent label wording; icon version not in footer |
