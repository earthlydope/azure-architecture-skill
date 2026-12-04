# Diagram standards: easy to read, hard to misread

Evaluators read architecture pages fast, often printed, often next to the answer text. A good page lets them say what it shows in one sentence after thirty seconds. These rules follow the style of the Azure Architecture Center and what reviewers consistently find hard.

## 1. One page, one question

- The title states the answer, not the topic: "Every fact is an event on one private backbone", not "Architecture".
- A one-line subtitle says scope: region, environment, what is in and out.
- If a page answers two questions, split it.

## 2. Layout

- Flow left to right: sources → ingest → process → store → serve → users. Platform services (identity, security, monitoring) sit in a band along the bottom.
- Group by **trust boundary** first (tenant, subscription, virtual network, Microsoft-managed, third party), then by function. Boundaries are labelled containers with the same style on every page.
- Align to a grid; equal spacing; no diagonal lines; avoid crossing arrows (re-order boxes before adding bends).
- About 25–30 icons per page at most. Above that, readers stop reading. Move detail to a lower-level page and reference it ("see Level 3c").

## 3. Icons and labels

- Official Microsoft icons only, latest pack (see `icons.md`). One icon per service, not decoration.
- Every icon has a label: the current product name on line one, its role in this design on line two ("Azure Event Hubs Premium" / "event backbone, private only").
- Customer systems and third parties use plain neutral tiles (grey), supplier components one accent colour, Microsoft services their icons. State this in the legend.
- Same component, same name, icon and colour on every page.

## 4. Lines

- Use at most three or four line styles and explain them in the legend (for example: data flow, event published or read, human decision, replication, identity trust).
- Number the main steps on the arrows (1, 2, 3…) and explain them in a short "Data flow" key at the bottom, one sentence per number.
- Label an arrow when the protocol or direction is not obvious (HTTPS 443, AMQP 5671, Kafka 9093, site-to-site IPsec).
- Arrowheads show direction of the call or the data; say which in the legend.

## 5. Text

- Plain words, short phrases. Avoid jargon the reader has to look up; spell out acronyms once per page.
- Font size readable when printed: body text at least 12 pt on A4 pages that will be submitted or printed, at least 9–10 pt on A3 working pages. Never shrink text to fit: cut words or split the page.
- Use the reader's own terms (their team names, roles, phase names and reference numbers).

## 6. Colour and accessibility

- Colour is never the only signal: pair it with line style, label or icon.
- Use sufficient contrast (WCAG AA for text on fills); test the page in greyscale.
- Keep fills pale so icons and text stand out.

## 7. Every page has

- Title, subtitle, legend (key), numbered data-flow notes where there are flows.
- Footer: document name, page or level reference, version, **as-of date**, "Icons: <pack and version>".
- A clear marker for anything in a later phase (dashed outline and the word "Later phase"), so it is not mistaken for Day-1 scope.
- A marker for anything in preview (for example a small "Preview" tag) if a preview feature appears at all.

## 8. Words and pictures must match

Every component on a page must be named in the accompanying text, and every service the text relies on must appear on at least one page. `consistency_check.py` checks this. Evaluators score what is written; a diagram showing something the text does not explain earns nothing and can raise doubt.

## 9. Files

- Keep the `.drawio` source, and export PNG (for documents) and PDF (for packs) from it; never edit an export.
- Name files with a level and topic: `L3c Networking and security.drawio`.
- After any change: re-export, re-run `drawio_lint.py` and `consistency_check.py`, update the footer version and date.
