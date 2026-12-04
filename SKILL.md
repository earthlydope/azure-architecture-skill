---
name: azure-architecture
description: Design, draw, review and gap-check Azure solution architectures to current Microsoft best practice, starting with today's date and a dated check of every Azure, Microsoft Fabric, Entra and security service used (GA, preview, retiring, renamed, available in the target regions), using only the latest official Microsoft icon packs. Covers solution, integration, data, deployment, networking, identity, security, AI security, governance, resilience and operations diagrams, and checks them for completeness, correctness and technical depth. Use this skill whenever someone asks for an Azure or Fabric architecture, architecture diagram, landing zone, network or security diagram, AI security design, an architecture review or gap analysis, a tender or proposal technical architecture, or asks whether an Azure service is GA, in preview or retired, even if they do not say "skill" or name a specific diagram.
---

# Azure Architecture

Build architectures that a reviewer can trust on three counts: **complete** (nothing a reviewer expects is missing), **correct** (every service, feature, SKU and claim is true *today*), and **deep enough** (sized, configured and justified, not just named). Then draw them so a busy evaluator understands each page in under a minute.

Azure changes every month. Services are renamed, features leave preview, SKUs retire. A diagram that was right in June can be wrong in December. That is why this skill starts with the date and a dated evidence trail, and why it never relies on memory alone for service status.

## Workflow

Follow these steps in order. Steps 1 and 2 are what make the rest trustworthy, so do not skip them even for a "quick diagram".

### Step 1. Establish today

Run `python3 scripts/asof.py`. Use the date it prints as the **as-of date** on every register, review and diagram footer. Never take the date from memory or from a document: your training knowledge has a cut-off, and anything "recent" in it may already be out of date.

### Step 2. Check the currency of every service (the service register)

Every service, feature and SKU in the design gets a row in a service register with a status, a source URL and the date checked.

1. Create or refresh the register:
   `python3 scripts/service_register.py init --out <work>/service-register.csv --from <diagram.drawio> <answer.docx> ...`
   It detects services named in the files (using `scripts/catalogue.json`, which knows current names and old aliases) and seeds one row each.
2. Look up each row: `python3 scripts/learn_lookup.py "<service or feature>"` (add `--path <product-folder>` such as `event-hubs` to keep results on the product's own pages, or `--url <page>` to inspect a page you already found). It queries Microsoft Learn, opens the best pages and reports title, page date, and any "preview", "retire" or "deprecated" wording it finds. Confirm against the sources in `references/currency-check.md` (Azure updates, retirements, region availability, Fabric "what's new"). Search the web when Learn is silent.
3. Record status (GA / Preview / Retiring / Retired / Unknown), the exact feature checked (status is per *feature and SKU*, not per product: "Event Hubs Premium geo-replication" not "Event Hubs"), UK region availability when the design is UK-only, retirement dates, and renames.
4. Run `python3 scripts/service_register.py check <work>/service-register.csv --contract-end <date>` to flag unknowns, stale checks (older than 30 days by default), preview features on the critical path, and anything retiring before the end of the contract.

Rules that come from this, and why:
- **Only claim "generally available" for a feature with a dated GA source.** A statement such as "all Microsoft services are GA" is a contractual-quality claim; one preview feature makes it false.
- **Preview on a production critical path needs an explicit, recorded decision** with a fallback, because previews carry no SLA and can change or be withdrawn.
- **Use current names** (for example Microsoft Entra ID, Microsoft Foundry, Microsoft Sentinel). Old names signal stale work to an evaluator. `references/currency-check.md` lists the renames and retirements to check every time; verify them, do not trust the list blindly.
- When you cannot confirm a status, write "Unknown – to verify" and say so. Do not guess.

`references/service-catalogue.md` gives a broad map of Azure services by domain (GA and preview), as a starting list of what *could* belong in a design. It is a prompt for completeness, not evidence of status.

### Step 3. Use only the latest official icons

Run `python3 scripts/fetch_icons.py check`. It reads Microsoft's official icon pages and reports the newest pack for Azure, Microsoft Fabric, Microsoft Entra, Power Platform, Dynamics 365 and Microsoft 365, with versions and page dates, and compares them with what is installed under `assets/icons/`.

- Downloading a pack is a file download: **ask the person first**, giving the file name, source URL and size that `check` prints. Then run `python3 scripts/fetch_icons.py download --pack azure --yes` (or `fabric`, `entra`, `powerplatform`, `dynamics`, `all`). It writes `assets/icons/manifest.json` with version, source, date and SHA-256.
- Installed now: Azure icons V25, Fabric icons v6.1.0 and Entra icons (Oct 2023) (`assets/icons/manifest.json`). Re-run `check` before each piece of work: if a newer pack appears, ask, then download it.
- Find the right icon with `python3 scripts/fetch_icons.py find "Event Hubs"` (matching ignores separators and plurals, so `find Eventhouse` finds `event_house`).
- Do not use draw.io's built-in Azure shapes (`mxgraph.azure.*`, `img/lib/azure2/*`) or icons copied from old decks: they lag the official set and some show old product names. `drawio_lint.py` flags them.
- Put the icon pack and version on each page footer ("Icons: Azure Public Service Icons V25, Fabric icons (date)"), so a reviewer can see they are current.
- Follow Microsoft's icon terms: use icons to represent the service, do not alter, crop or recolour them. See `references/icons.md`.

### Step 4. Design the views

Use the view set in `references/views-catalogue.md`. For a full solution, expect these views, each answering one question:

| View | Question it answers |
|---|---|
| Context (L0) | Who and what is outside the boundary, and what crosses it? |
| Business–technology (L1) | Which business outcomes does each capability serve? |
| Solution / logical (L2) | Which building blocks exist and how do they talk? |
| Integration and event flow | How does a real event move end to end, with timings? |
| Data architecture and lifecycle | Where is data stored, classified, retained, governed, deleted? |
| Deployment / physical | Which resources, SKUs, zones and regions run it? |
| Networking | Hub and spoke, subnets, IP plan, DNS, ingress, egress, hybrid links, private endpoints |
| Identity and access | Tenants, guest access, Conditional Access, PIM, managed identities, role matrix |
| Security (defence in depth) | Controls per layer, mapped to a benchmark |
| AI security | AI assets, threats, controls, human oversight, monitoring |
| Governance | Management groups, policy, tagging, cost, data and AI governance |
| Resilience and DR | RTO/RPO per component, failover order, what is not replicated |
| Operations and DevSecOps | Monitoring, alerting, on-call, release path, supply-chain controls |

Not every engagement needs all thirteen; a tender usually needs L2 plus networking, security, AI and resilience, at minimum. Choose deliberately and state which views were left out and why.

`references/ai-security.md` covers the AI security view in depth (threat models, controls for ML models and for generative AI and agents, and what to verify). `references/review-checklists.md` covers the depth expected per view.

### Step 5. Draw for readability

Read `references/diagram-standards.md` before drawing. The short version:
- One question per page, a title that states the answer ("Every fact is an event on one private backbone"), and a one-line subtitle.
- Left to right flow (sources → ingest → process → store → serve → users), with trust boundaries as labelled containers.
- At most about 25–30 icons per page; split pages rather than shrink text. Text at a size the reader can read when printed (follow any minimum the reader sets, for example 12 pt on printed submission pages).
- Numbered steps on the arrows with a short "data flow" key at the bottom; a legend for line styles and colours.
- The same component has the same name, icon and colour on every page.
- Footer: title, version, as-of date, icon pack versions, page reference.

Start new pages from `assets/page-frame-template.drawio` (title, scope line, key, trust-boundary containers, later-phase style, step marker, data-flow notes, footer). Draw in draw.io (`.drawio`), keep the source next to PNG/PDF exports, and regenerate exports after every change. If the environment has the draw.io desktop app, export with its command line (`drawio -x -f png -o out.png in.drawio`).

### Step 6. Review for gaps

Run both scripts, then apply the checklists:

1. `python3 scripts/drawio_lint.py <file.drawio> [--min-font 12]` – per page: icon count, unlabelled arrows, tiny fonts, missing title, legend or footer, non-official icons, duplicate labels.
2. `python3 scripts/consistency_check.py --diagrams <*.drawio> --text <answers.docx|.md> [--register service-register.csv]` – services named in the words but not drawn, drawn but never explained, and old names.
3. Work through `references/review-checklists.md`:
   - **Completeness** – Well-Architected pillars, Cloud Adoption Framework landing-zone design areas, the views above, every non-functional requirement traced to a component.
   - **Correctness** – every service/feature/SKU current and available in-region, limits respected (for example a service with no private link cannot sit behind one), numbers that add up (RTO/RPO, throughput, cost), words and diagrams that match.
   - **Depth** – SKUs and tiers, zones and regions, network ranges and ports, authentication method for every connection, data classification, sizing assumptions, and the evidence behind every claim.
4. Write a gap register (`assets/gap-register-template.csv`): ID, view, gap, category (completeness / correctness / depth / readability), severity (High / Medium / Low), evidence, fix, owner, status. High means "an evaluator could mark us down or the design could fail"; fix those first.

### Step 7. Hand over

Deliver, in one folder: the `.drawio` sources, PNG/PDF exports, the service register (CSV and a Markdown table from `service_register.py md`), the gap register, and a short change note (what changed, as-of date, what is still unverified). Say plainly what you could not verify.

## Scripts

All scripts are plain Python 3 with no extra packages. Run them with `--help` for options.

| Script | Purpose |
|---|---|
| `scripts/asof.py` | Today's date and time (local and UTC) for the as-of stamp |
| `scripts/service_register.py` | `init`, `check`, `md`: build and audit the dated service register |
| `scripts/learn_lookup.py` | Search Microsoft Learn and report status wording and page dates |
| `scripts/fetch_icons.py` | `check`, `download`, `find`: latest official Microsoft icon packs |
| `scripts/drawio_lint.py` | Readability and icon checks on `.drawio` files |
| `scripts/consistency_check.py` | Words versus diagrams versus register |
| `scripts/catalogue.json` | Canonical service names, aliases, old names and categories (edit `build_catalogue.py`, then run it) |
| `assets/page-frame-template.drawio` | Blank page with title, key, boundaries, steps, notes and footer |
| `assets/service-register-template.csv`, `assets/gap-register-template.csv` | Register formats with one example row each |

## Reference files (read when needed)

| File | Read it when |
|---|---|
| `references/currency-check.md` | Checking service status, renames, retirements, regions |
| `references/service-catalogue.md` | Making sure no relevant service or capability was forgotten |
| `references/views-catalogue.md` | Deciding which views to draw and what each must contain |
| `references/diagram-standards.md` | Drawing or restyling any page |
| `references/review-checklists.md` | Reviewing completeness, correctness and depth |
| `references/ai-security.md` | Any design with machine learning, generative AI or agents |
| `references/icons.md` | Choosing, downloading or citing icons |
