# Currency check: is each service current, available and named correctly today?

Status in Azure is per **feature, SKU and region**, and it changes monthly. This file says where to look, how to record what you find, and which known changes to re-check every time.

## 1. Procedure

1. Get today's date: `python3 scripts/asof.py`. Write it on everything as the as-of date.
2. List every service, feature and SKU in the design (`service_register.py init`). Split products into the features you actually rely on, for example:
   - "Event Hubs Premium" and separately "Event Hubs geo-replication";
   - "Stream Analytics" and separately "Stream Analytics virtual network integration";
   - "API Management Premium v2 virtual network injection".
3. For each row, check the sources below, newest first. Record status, source URL, page date and date checked.
4. Check region availability for every row against the target regions (for UK-only designs: UK South and UK West), including availability zones where the design relies on zone redundancy.
5. Check retirements and renames (section 3).
6. Run `service_register.py check` and resolve every flag, or record the decision.

Statuses: **GA** (generally available, with SLA), **Preview** (public or private preview, no SLA), **Retiring** (announced retirement date), **Retired**, **Unknown** (could not confirm: say so in the deliverable).

## 2. Sources, in order of trust

| Source | Use it for | URL |
|---|---|---|
| Microsoft Learn product pages and "What's new" | Feature status, limits, "(preview)" labels, page date (`ms.date`) | https://learn.microsoft.com (search API used by `learn_lookup.py`) |
| Azure Updates | Announcements of GA, preview, retirement | https://azure.microsoft.com/updates/ |
| Azure retirement notices | Retirement dates and migration paths | Azure Updates filtered to "Retirements"; Azure Advisor "Service Retirement" workbook in the portal |
| Products by region | Region availability | https://azure.microsoft.com/explore/global-infrastructure/products-by-region/ |
| Service limits and quotas | Throughput, sizes, connection limits | Learn: "Azure subscription and service limits" and each service's limits page |
| Service Level Agreements | SLA percentages and conditions (zone redundancy, SKU) | https://www.microsoft.com/licensing/docs/view/Service-Level-Agreements-SLA-for-Online-Services |
| Microsoft Fabric What's new, roadmap, region availability | Fabric workloads and features | https://learn.microsoft.com/fabric/fundamentals/whats-new ; https://roadmap.fabric.microsoft.com ; https://learn.microsoft.com/fabric/admin/region-availability |
| Microsoft Entra What's new | Identity features and retirements | https://learn.microsoft.com/entra/fundamentals/whats-new |
| Microsoft Foundry model availability | Model and feature availability by region, data zones | Learn: Foundry models "region availability" pages |
| Azure Architecture Center, Well-Architected, Cloud Adoption Framework | Current reference architectures and guidance | https://learn.microsoft.com/azure/architecture/ ; https://learn.microsoft.com/azure/well-architected/ ; https://learn.microsoft.com/azure/cloud-adoption-framework/ |
| Microsoft cloud security benchmark | Security control baseline | https://learn.microsoft.com/security/benchmark/azure/ |
| Azure Verified Modules | Current IaC modules per resource | https://aka.ms/avm |

Blogs, partner posts and community answers are leads, not evidence. Confirm on Learn or Azure Updates.

## 3. Watch list: renames and retirements to re-check every time

The "last known" column is from model knowledge (to mid-2026) and is **not evidence**. Verify each against the sources above and record the result in the register.

| Check | Last known (unverified) | Why it matters |
|---|---|---|
| Azure Active Directory | Renamed Microsoft Entra ID (2023) | Old name signals stale work |
| Azure AI Studio / Azure AI Foundry | Renamed Microsoft Foundry (late 2025); Azure OpenAI offered as models in Foundry | Product and icon names on diagrams |
| Azure Sentinel | Microsoft Sentinel; the experience is moving into the Microsoft Defender portal | Where the SOC works; diagram labels |
| Data Activator (Fabric) | Called Activator, part of Real-Time Intelligence | Naming on Fabric pages |
| Log Analytics agent (MMA) | Retired August 2024; Azure Monitor Agent replaces it | Monitoring design |
| Application Gateway v1 | Retirement announced (2026) | Use v2 only |
| Basic public IP and Basic Load Balancer | Retired September 2025 | Use Standard SKUs |
| Default outbound internet access for VMs | Being retired for new virtual networks (private subnets by default) | Egress must be explicit (Firewall or NAT Gateway) |
| Azure Front Door (classic), Azure CDN (classic) | Retirement announced | Use Front Door Standard/Premium |
| Azure Cache for Redis | Retirement announced in favour of Azure Managed Redis | Caching choice |
| API Management v2 tiers | Basic v2, Standard v2, Premium v2 with different network options (integration versus injection, private endpoint) | Network diagram must match the tier |
| Container Apps environments | Workload profiles environment is the current model | SKU and networking |
| Event Hubs geo-replication | Newer feature for Premium/Dedicated; check status and RPO behaviour | DR claims |
| Stream Analytics virtual network integration | Check status, SKU and region | Private detection path |
| Fabric Eventstream private network access, Fabric managed private endpoints, workspace private link | Several features with differing status; workspace private link blocks some features | Private ingestion claims |
| Fabric Apps | Check GA status, SLA, region support and limits (private networking, identity providers, regional replication) before designing screens on them | Screens built on them inherit those limits |
| Defender for Cloud plan names | Defender CSPM, Defender for Containers, Defender for APIs, Defender for AI services | Security view labels and cost |
| Microsoft Purview data governance | New Unified Catalog experience; data security posture for AI | Governance view |
| Entra workload and agent identities | Workload ID; agent identity features for AI agents | Identity view for agents |

Add new items to this table as you find them, with the date checked.

## 4. How to word status in documents

- GA, confirmed: "Azure Event Hubs Premium (generally available)". Keep the source in the register, not in the body text.
- Preview: name it, say it is in preview, give the fallback: "Fabric X is in preview; until it is generally available, the service uses Y."
- Unknown: do not write "generally available". Write the plain capability and add the item to the open-items list.
- Never write a blanket "all services are generally available" unless every row in the register is GA with a source dated within 30 days.
