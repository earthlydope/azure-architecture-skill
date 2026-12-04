# Service catalogue: what could belong in the design

Use this as a completeness prompt: for each domain, ask "do we need something here, and if not, why not?". It lists services across GA and preview. **It is not evidence of status**: every service you use goes into the service register with a dated check (see `currency-check.md`). Names are current names as last known; `scripts/catalogue.json` holds aliases and old names.

## Table of contents
1. Compute and containers
2. Integration and messaging
3. Data stores
4. Analytics and Microsoft Fabric
5. AI and machine learning
6. Identity
7. Security
8. Networking
9. Management, governance and cost
10. Monitoring and operations
11. Resilience and backup
12. DevOps and supply chain
13. Web, API and user experience
14. Hybrid and edge

## 1. Compute and containers
Azure Container Apps (workload profiles, jobs, dynamic sessions), Azure Kubernetes Service (Automatic, Standard), Azure App Service, Azure Functions (Flex Consumption, Premium), Azure Container Instances, Azure Batch, Virtual Machines and Scale Sets, Azure Spring Apps successor options, Azure Container Registry.
*Ask:* scaling model (KEDA rules), zone redundancy, cold start, private networking, managed identity, image source and scanning.

## 2. Integration and messaging
Azure Event Hubs (Standard, Premium, Dedicated; Capture; Schema Registry; geo-replication; Kafka endpoint), Azure Service Bus, Azure Event Grid (namespaces, MQTT broker, pull delivery), Azure Logic Apps (Standard), Azure API Management (classic and v2 tiers, self-hosted gateway, AI gateway policies), Azure Relay, Azure Data Factory, Azure Web PubSub, Azure SignalR Service, Azure Notification Hubs, Azure Communication Services.
*Ask:* ordering and partitioning keys, idempotency, dead-lettering, replay window, schema evolution, back-pressure, exactly-once or at-least-once.

## 3. Data stores
Azure SQL Database (Hyperscale, Business Critical, General Purpose, serverless; failover groups, geo-replication), Azure SQL Managed Instance, Azure Database for PostgreSQL flexible server, Azure Cosmos DB (NoSQL, for PostgreSQL, for MongoDB vCore), Azure Managed Redis, Azure Storage (Blob, Data Lake Storage, Files, Queues, Tables), Azure Data Explorer, Azure Managed Instance for Apache Cassandra.
*Ask:* system of record, consistency, backup and point-in-time restore, geo-replication, encryption keys, retention and deletion.

## 4. Analytics and Microsoft Fabric
Microsoft Fabric: OneLake (shortcuts, mirroring), Lakehouse, Warehouse, SQL database in Fabric, Data Factory (pipelines, dataflows, copy job), Real-Time Intelligence (Eventstream, Eventhouse, KQL database, Activator, Real-Time Dashboards, Real-Time hub), Data Science (notebooks, MLflow experiments and models), Power BI (semantic models, reports, Direct Lake), Fabric Apps, Fabric data agents, Operations agents, Fabric capacities (F SKUs), Fabric deployment pipelines and Git integration, workspace identity, managed private endpoints, private link.
Also Azure Databricks, Azure Synapse Analytics (check positioning versus Fabric), Azure Stream Analytics, Azure Data Explorer, Microsoft Purview.
*Ask:* capacity sizing and smoothing, region and cross-region behaviour (BCDR), private access options and what they block, tenant settings, licensing for viewers.

## 5. AI and machine learning
Microsoft Foundry (projects, model catalogue including Azure OpenAI models, Agent Service, evaluations, tracing, AI red teaming), Azure AI Content Safety (Prompt Shields, groundedness detection, protected material), Azure AI Search, Azure AI Language, Speech, Vision, Document Intelligence, Azure Machine Learning (registries, managed online endpoints, responsible AI dashboard), Fabric Data Science, Azure OpenAI data zones and provisioned throughput, Copilot Studio, Microsoft 365 Copilot extensibility.
*Ask:* where inference runs (data residency), what data the model sees, grounding sources, evaluation and red-team evidence, human oversight, model versioning and rollback. See `ai-security.md`.

## 6. Identity
Microsoft Entra ID (Conditional Access, MFA, B2B collaboration and cross-tenant access settings, external ID for customers, Privileged Identity Management, access reviews, entitlement management, identity protection, workload identities, managed identities, workload identity federation, app registrations), Entra Private Access and Internet Access (Global Secure Access), Entra Verified ID, agent identities for AI agents.
*Ask:* which tenant hosts what, how external users sign in, how services authenticate to each other with no secrets, how admins get just-in-time access.

## 7. Security
Microsoft Defender for Cloud (CSPM, Defender for Servers, Containers, Databases, Storage, Key Vault, APIs, App Service, Resource Manager, DNS, AI services), Microsoft Sentinel (in the Defender portal), Microsoft Defender XDR, Azure Key Vault and Managed HSM, Azure Policy and regulatory compliance dashboards, Microsoft Purview (Information Protection labels, DLP, Insider Risk, DSPM for AI, audit), Azure DDoS Protection (network and IP), Azure Web Application Firewall (Application Gateway, Front Door), Azure Firewall (Standard, Premium with TLS inspection and IDPS), confidential computing, customer-managed keys, Azure Attestation.
*Ask:* control per layer, detection to response path, key ownership, logging retention, who runs the SOC.

## 8. Networking
Virtual networks (hub and spoke, or Virtual WAN), network security groups, application security groups, user-defined routes, Azure Firewall and Firewall Manager, NAT Gateway, Private Link and private endpoints, Private DNS zones and DNS Private Resolver, VPN Gateway (zone-redundant SKUs, active-active), ExpressRoute, Azure Bastion, Application Gateway v2 and WAF, Azure Front Door Standard/Premium, Traffic Manager, Load Balancer Standard, Azure Virtual Network Manager (security admin rules), network watcher and flow logs (virtual network flow logs), DDoS Protection.
*Ask:* IP plan, name resolution both ways for hybrid, ingress path and its WAF, egress path and allow-list, east–west controls, zone redundancy, what happens in a region failure.

## 9. Management, governance and cost
Management groups, subscriptions (landing-zone design), Azure Policy and initiatives, Azure Blueprints successor (deployment stacks, template specs), tags, resource locks, Azure Lighthouse (cross-tenant management), Cost Management budgets and alerts, reservations and savings plans, Azure Advisor, Azure Resource Graph, Azure Arc, Microsoft Purview data governance, Azure Verified Modules, Azure Landing Zones accelerator.
*Ask:* who owns which subscription, which policies enforce region, SKU, encryption and diagnostics, how cost is visible to the customer.

## 10. Monitoring and operations
Azure Monitor (metrics, alerts, action groups, workbooks, managed Grafana, managed Prometheus), Log Analytics (analytics, basic and auxiliary tables, data collection rules), Application Insights with OpenTelemetry, Azure Monitor Agent, Change Analysis, Service Health and Resource Health, Fabric capacity metrics and workspace monitoring, Azure Chaos Studio, Azure Load Testing.
*Ask:* service-level objectives and how they are measured (for event platforms: event age, consumer lag, dead-letter rate), on-call routing, runbooks.

## 11. Resilience and backup
Availability zones, region pairs and non-paired strategies, Azure Backup, Azure Site Recovery, SQL failover groups and point-in-time restore, Storage redundancy (ZRS, GZRS, RA-GZRS), Event Hubs geo-replication, Key Vault replication, Container Registry geo-replication, Traffic Manager or Front Door for failover, Fabric BCDR settings.
*Ask:* RTO and RPO per component, what is *not* replicated, the failover order, how often it is tested, how DNS and certificates move.

## 12. DevOps and supply chain
Azure DevOps (Repos, Pipelines, environments and approvals), GitHub (Actions, Advanced Security, Dependabot, code scanning, secret scanning), GitHub Advanced Security for Azure DevOps, Bicep and Terraform with Azure Verified Modules, deployment stacks, container image signing and SBOMs, Defender for DevOps (in Defender CSPM), workload identity federation for pipelines.
*Ask:* who can deploy, with which identity, from which commit, with which checks; how secrets are kept out of code; how infrastructure drift is caught.

## 13. Web, API and user experience
Azure Static Web Apps, App Service, Front Door, Application Gateway, API Management developer portal, Azure Maps (Entra or SAS authentication), Power Apps and Power Pages, Fabric Apps, Teams apps.
*Ask:* authentication model, accessibility (WCAG 2.2 AA), browser support, offline behaviour, map licensing.

## 14. Hybrid and edge
Azure Arc, Azure Local, Azure IoT Operations, Azure IoT Hub, Azure Digital Twins status, site-to-site VPN, ExpressRoute.
*Ask:* where data is born, how it gets in, what runs on site.
