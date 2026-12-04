"""Regenerates catalogue.json from the compact table below. Edit the table, then run:  python3 build_catalogue.py
Columns: canonical name | category | aliases (;) | old names (;) | label-only aliases (;)
Aliases match anywhere in text (case-insensitive, whole words). Label-only aliases match only a whole diagram label, because
short words such as 'Storage' or 'Policy' would give false hits in prose. Old names are reported as outdated wording."""
import json, os
T = r"""
Azure Container Apps|compute|Container Apps;ACA||
Azure Kubernetes Service|compute|AKS;Kubernetes Service||
Azure App Service|compute|App Service;Web Apps||
Azure Functions|compute|Function App;Functions app||Functions
Azure Container Registry|compute|Container Registry;ACR||
Azure Container Instances|compute|Container Instances||
Virtual Machines|compute|Azure Virtual Machines;Virtual Machine Scale Sets||VM
Azure Event Hubs|integration|Event Hubs;Event Hub|;|Event Hubs Premium
Event Hubs Capture|integration|Event Hubs Capture||Capture
Azure Schema Registry|integration|Schema Registry||
Azure Service Bus|integration|Service Bus||
Azure Event Grid|integration|Event Grid||
Azure Logic Apps|integration|Logic Apps;Logic App||
Azure API Management|integration|API Management;APIM||
Azure Data Factory|integration|Data Factory;ADF||
Azure Web PubSub|integration|Web PubSub||
Azure SignalR Service|integration|SignalR||
Azure Stream Analytics|analytics|Stream Analytics;ASA||
Azure SQL Database|data|SQL Database;Azure SQL||SQL backups
Azure SQL Managed Instance|data|SQL Managed Instance||
Azure Database for PostgreSQL|data|PostgreSQL flexible server;Azure Database for PostgreSQL||
Azure Cosmos DB|data|Cosmos DB;CosmosDB||
Azure Managed Redis|data|Managed Redis|Azure Cache for Redis;Redis Cache|
Azure Storage|data|Storage account;Blob Storage;Data Lake Storage;ADLS||Storage
Azure Data Explorer|analytics|Data Explorer;ADX;Kusto||
Microsoft Fabric|analytics|Fabric||
Fabric Apps|analytics|Fabric App;Fabric Apps||
OneLake|analytics|OneLake||
Fabric Lakehouse|analytics|Lakehouse||
Fabric Warehouse|analytics|Fabric Warehouse||
SQL database in Fabric|analytics|SQL database in Fabric||
Fabric Eventstream|analytics|Eventstream;Eventstreams||
Fabric Eventhouse|analytics|Eventhouse;KQL database||
Fabric Activator|analytics|Activator|Data Activator;Reflex|
Fabric Real-Time Dashboards|analytics|Real-Time Dashboard;Real-Time Dashboards||
Fabric Data Science|analytics|Data Science;MLflow||
Fabric Data Factory pipelines|analytics|Data pipeline;Data pipelines;Dataflow Gen2||Pipelines
Fabric Operations agents|ai|Operations Agent;Operations Agents||
Fabric data agents|ai|Fabric data agent;data agents||
Power BI|analytics|Power BI;semantic model||
Azure Databricks|analytics|Databricks||
Azure Synapse Analytics|analytics|Synapse||
Microsoft Purview|governance|Purview|Azure Purview|
Microsoft Foundry|ai|Foundry;Foundry Agent Service|Azure AI Foundry;Azure AI Studio;AI Studio|
Azure OpenAI|ai|Azure OpenAI;OpenAI models in Foundry|Azure OpenAI Service|
Azure AI Content Safety|ai|Content Safety;Prompt Shields;groundedness detection||
Azure AI Search|ai|AI Search|Azure Cognitive Search;Cognitive Search|
Azure AI Language|ai|AI Language|Text Analytics;LUIS|
Azure AI Document Intelligence|ai|Document Intelligence|Form Recognizer|
Azure Machine Learning|ai|Azure Machine Learning;Azure ML;AML||
Microsoft Entra ID|identity|Entra ID;Microsoft Entra;Entra|Azure Active Directory;Azure AD;AAD|
Conditional Access|identity|Conditional Access||
Privileged Identity Management|identity|Privileged Identity Management;PIM||
Managed identities|identity|Managed identity;Managed identities;workload identity||
Entra B2B collaboration|identity|B2B;guest access;cross-tenant access||
Microsoft Defender for Cloud|security|Defender for Cloud;Defender CSPM|Azure Security Center;Azure Defender|
Microsoft Sentinel|security|Sentinel|Azure Sentinel|
Microsoft Defender XDR|security|Defender XDR|Microsoft 365 Defender|
Azure Key Vault|security|Key Vault||
Azure Managed HSM|security|Managed HSM||
Azure DDoS Protection|security|DDoS Protection;DDoS IP Protection;DDoS||
Azure Web Application Firewall|security|Web Application Firewall;WAF||
Azure Firewall|networking|Azure Firewall;Firewall Premium||Firewall
Azure Application Gateway|networking|Application Gateway;App Gateway||
Azure Front Door|networking|Front Door||
Azure Traffic Manager|networking|Traffic Manager||
Azure Private Link|networking|Private Link;private endpoint;private endpoints||
Azure Private DNS|networking|Private DNS;Private DNS zones;DNS Private Resolver||
Azure VPN Gateway|networking|VPN Gateway;site-to-site VPN||
Azure ExpressRoute|networking|ExpressRoute||
Azure Bastion|networking|Bastion||
Azure Virtual Network|networking|Virtual network;VNet;hub and spoke;spoke virtual network;hub virtual network||
Azure Virtual WAN|networking|Virtual WAN||
Azure NAT Gateway|networking|NAT Gateway||
Network security groups|networking|Network security group;NSG;NSGs||
Azure Virtual Network Manager|networking|Virtual Network Manager;AVNM||
Azure Maps|ux|Azure Maps||
Azure Static Web Apps|ux|Static Web Apps||
Power Apps|ux|Power Apps;model-driven app||
Dataverse|data|Dataverse||
Microsoft Teams|ux|Microsoft Teams;Teams account;Teams app||Teams
Azure Monitor|operations|Azure Monitor||
Log Analytics|operations|Log Analytics||
Application Insights|operations|Application Insights;App Insights||
Azure Monitor Agent|operations|Azure Monitor Agent;AMA|Log Analytics agent;Microsoft Monitoring Agent;MMA|
Azure Managed Grafana|operations|Managed Grafana;Grafana||
Azure Load Testing|operations|Load Testing||
Azure Chaos Studio|operations|Chaos Studio||
Azure Policy|governance|Azure Policy||Policy
Management groups|governance|Management group;Management groups||
Microsoft Cost Management|governance|Cost Management||
Azure Lighthouse|governance|Lighthouse||
Azure Advisor|governance|Azure Advisor||Advisor
Azure Backup|resilience|Azure Backup||Backup
Azure Site Recovery|resilience|Site Recovery;ASR||
Azure DevOps|devops|Azure DevOps;Azure Pipelines;Azure Repos||
GitHub|devops|GitHub;GitHub Actions;GitHub Advanced Security||
Bicep|devops|Bicep||
Terraform|devops|Terraform||
Azure Verified Modules|devops|Azure Verified Modules;AVM||
Azure Arc|hybrid|Azure Arc;Arc-enabled||
Azure IoT Hub|hybrid|IoT Hub||
Azure Communication Services|integration|Communication Services||
"""
out=[]
for line in T.strip().splitlines():
    name,cat,al,old,lab=(line.split('|')+['','','',''])[:5]
    sp=lambda s:[x.strip() for x in s.split(';') if x.strip()]
    out.append({"name":name.strip(),"category":cat.strip(),"aliases":sp(al),"old_names":sp(old),"label_aliases":sp(lab)})
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'catalogue.json')
json.dump({"note":"Canonical Microsoft cloud service names with aliases. Names are as last known; status is NOT recorded here (see the service register).","services":out},open(p,'w'),indent=1)
print(f"wrote {p}: {len(out)} services")
