# AI security: what to show and what to check

AI adds assets and attack paths that a normal security view does not cover: models, training data, prompts, tools an agent can call, and decisions people take on the model's advice. This file covers classical machine learning (scoring, anomaly detection, forecasting) and generative AI and agents. Verify every product feature named here with `learn_lookup.py` before relying on it; AI services change fastest of all.

## 1. Inventory first

List every AI asset, because you cannot protect what is not on the page:

| Asset | Examples | Record |
|---|---|---|
| Models | Scoring model, anomaly detector, forecasting model, foundation model deployment | Name, version, owner, where trained, where served, registry |
| Data | Training sets, features, labels, evaluation sets, grounding indexes | Classification, lineage, retention |
| Prompts and system messages | Templates, few-shot examples | Version control, who can change |
| Agents and tools | Functions or APIs a model can call | Scope, identity, approval needed |
| Endpoints | Inference APIs, batch jobs | Network exposure, authentication, rate limits |
| Outputs | Scores, explanations, generated text, recommended actions | Who sees them, whether a person must approve |

## 2. Threats to consider

Map each to its framework reference so a reviewer sees it is systematic.

**Generative AI and agents (OWASP Top 10 for LLM Applications, latest edition):** prompt injection (direct and indirect, through documents or feeds), sensitive information disclosure, supply chain (models, plugins, packages), data and model poisoning, improper output handling, excessive agency, system prompt leakage, vector and embedding weaknesses, misinformation and over-reliance, unbounded consumption.

**Classical ML (OWASP Machine Learning Security Top 10, MITRE ATLAS):** input manipulation and evasion, data poisoning, model inversion and membership inference, model theft, supply-chain attacks on libraries and models, transfer-learning attacks, output integrity, model skew and drift.

**Domain-specific:** for operational decision support, the worst case is a wrong or manipulated alert leading a person to a wrong action, or an attacker suppressing a real alert. Consider feed spoofing and poisoning of learned baselines.

## 3. Controls to show

| Layer | Controls |
|---|---|
| Governance | AI asset register; model cards; owner and approver per model; change control for models, prompts and rules; responsible AI impact assessment; alignment to the customer's AI policy and to standards such as ISO/IEC 42001 and the NIST AI Risk Management Framework where asked |
| Data | Lineage from source to feature to model; data validation before training; separation of training and serving data; protection against poisoning (signed or trusted sources, anomaly checks on training data); retention and deletion |
| Model lifecycle | Registry with versions and rollback; shadow or canary deployment; evaluation gates (accuracy, bias and fairness, robustness) before promotion; reproducible training |
| Serving | Private endpoints or authenticated APIs; managed identity; rate limits and quotas; input validation; output validation and handling as untrusted |
| Generative AI | Content filtering and prompt-attack detection (for example Azure AI Content Safety and Prompt Shields); grounding with citations and groundedness checks; least-privilege tools; no secrets in prompts; data residency of inference (data zones, cross-geography settings); no training on customer data |
| Agents | Each agent has its own identity and least-privilege access; tool calls need approval for anything that changes state; allow-listed tools; full tracing of tool calls |
| Human oversight | A person approves consequential actions; explanations shown with every recommendation; easy override with reason captured; automation off by default until the customer approves |
| Monitoring | Drift and accuracy monitoring; abuse and anomaly detection on endpoints (for example Defender for Cloud threat protection for AI services); logging of prompts and outputs with privacy controls; feedback loop |
| Assurance | Evaluation results; AI red teaming (manual and automated) before go-live and after major changes; incident response playbook for AI-specific incidents |

## 4. What the AI security diagram should look like

Left: data sources and their trust level. Middle: the model lifecycle (train, evaluate, register, deploy) and the serving path, inside a boundary. Right: people and the decision point. Mark each threat with a small numbered marker on the component it targets and list threat → control in the key. Mark later-phase AI (for example generative summaries or agents) with a dashed outline and its own controls, so the evaluator sees it has been thought through before it exists.

## 5. Questions a reviewer will ask

- Which decisions can the AI take without a person? (Ideally none at the start.)
- How would you know if a model is wrong, drifting or being manipulated?
- Where does inference happen, and does any data leave the agreed region?
- How do you roll back a bad model or rule, and how fast?
- What evidence shows the model was tested for bias and robustness?
- For generative AI: what stops prompt injection through incoming data, and what can the model call?
