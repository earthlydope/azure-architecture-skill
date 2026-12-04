# Azure Architecture skill

A Claude skill for designing, drawing, reviewing and gap-checking Azure and Microsoft Fabric architectures to current practice.

## What it does

1. **Starts with today's date.** Every register, review and diagram footer carries an as-of date.
2. **Builds a dated service register.** Each service, feature and SKU gets a status (GA, preview, retiring, unknown), region availability, source link and date checked. It refuses a blanket "all services are generally available" claim unless every row has a dated GA source.
3. **Uses only the latest official Microsoft icons.** Azure, Microsoft Fabric and Entra packs, with a manifest of source, version, date and checksum.
4. **Covers 13 views**, including networking, identity, security, AI security, governance and resilience.
5. **Checks gaps** for completeness, correctness, technical depth and readability.

## Install as a Claude skill

```bash
git clone https://github.com/earthlydope/azure-architecture-skill.git ~/.claude/skills/azure-architecture
```

## Scripts (Python 3, no extra packages)

| Script | Purpose |
|---|---|
| `scripts/asof.py` | Today's date for the as-of stamp |
| `scripts/service_register.py` | `init`, `check`, `md`: the dated service register |
| `scripts/learn_lookup.py` | Look up status wording and page dates on Microsoft Learn |
| `scripts/fetch_icons.py` | `check`, `download`, `find`: official Microsoft icon packs |
| `scripts/drawio_lint.py` | Readability and icon checks on draw.io files |
| `scripts/consistency_check.py` | Do the words, the diagrams and the register agree? |

Start with `SKILL.md`; the detail is in `references/`.

## Microsoft icons

`assets/icons/` holds copies of Microsoft's official Azure (V25), Fabric (v6.1.0) and Entra (Oct 2023) icon packs.
They are © Microsoft. Microsoft permits their use in architecture diagrams, training materials and documentation only,
and reserves all other rights (see the terms on each icon page linked in `references/icons.md`).
**Keep this repository private, and do not redistribute the icon files.** To refresh them, run
`python3 scripts/fetch_icons.py check`, then `download --pack <name> --yes`.
