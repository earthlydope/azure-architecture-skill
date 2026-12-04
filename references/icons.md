# Icons: only the latest official Microsoft packs

## Official sources (checked 4 December 2026)

| Pack | Page | Download found on that date |
|---|---|---|
| Azure Public Service Icons | https://learn.microsoft.com/azure/architecture/icons/ | `Azure_Public_Service_Icons_V25.zip` (arch-center.azureedge.net, about 1.0 MB; page dated 9 Jul 2026) |
| Microsoft Fabric icons | https://learn.microsoft.com/fabric/fundamentals/icons | `Icons.zip` in the microsoft/fabric-samples repository (about 30 MB; page dated 3 Jul 2025) |
| Microsoft Entra architecture icons | https://learn.microsoft.com/entra/architecture/architecture-icons | "Microsoft Entra architecture icons – Oct 2023" (page dated 15 Aug 2023) |
| Power Platform icons | https://learn.microsoft.com/power-platform/guidance/icons | `Power-Platform-icons-scalable.zip` (page dated 18 Dec 2025) |
| Dynamics 365 icons | https://learn.microsoft.com/dynamics365/get-started/icons | `Dynamics-365-icons-scalable.zip` (page dated 23 Jan 2026) |
| Microsoft 365 icons and templates | https://learn.microsoft.com/microsoft-365/solutions/architecture-icons-templates | Linked from the page (page dated 30 Apr 2024) |

These were the latest on the date shown. **Always run `fetch_icons.py check` again**: it reads the pages live and reports what is current today.

## Installed in this skill (4 December 2026)

| Pack | Version | Files | Where |
|---|---|---|---|
| Azure Public Service Icons | V25 | 721 SVG | `assets/icons/azure/V25/` |
| Microsoft Fabric icons | v6.1.0 (the version folder inside `Icons.zip`) | 1,584 SVG (PNG copies left out of this repository) | `assets/icons/fabric/Icons/v6.1.0/package/dist/` |
| Microsoft Entra architecture icons | Oct 2023 (the latest Microsoft offers) | 14 SVG: Entra ID, ID Governance, Workload ID, Verified ID, Private Access, Internet Access and the product family, each in colour and black-and-white | `assets/icons/entra/Microsoft Entra architecture icons - Oct 2023/` |

`assets/icons/manifest.json` records source, page date, download date and SHA-256 for each pack.

Notes from installing:
- The Azure V25 pack has **no plain Microsoft Entra ID product icon**; it has Entra feature icons (PIM, ID Protection, managed identities, Global Secure Access and others). Use `Microsoft Entra ID color icon.svg` from the Entra pack for Entra ID itself, and the Azure V25 feature icons for PIM, managed identities and the like. Use the colour icons on architecture pages; the black-and-white ones are for monochrome documents.
- Fabric icon names use underscores (`event_house`, `one_lake`, `operations_agent`, `apps`). Use the `_item` icons for Fabric items and the `_color` icons for workloads; prefer the 48 or 64 pixel SVG.

## Rules

- Download only after the person agrees (it is a file download). `fetch_icons.py check` prints file name, source and size to ask with.
- Use the newest pack for each family. Where a newer Azure pack lacks a product that another family covers (for example Fabric items), use that family's official pack, not a third-party drawing.
- Do not use draw.io built-in Azure stencils (`mxgraph.azure.*`, `img/lib/azure2/*`, `img/lib/mscae/*`) or icons pasted from old slides: they lag the official set and may show old product names or retired designs.
- Microsoft's terms allow the icons in architecture diagrams, training and documentation that refer to the products. Do not crop, flip, recolour or distort them, and do not use them to imply endorsement.
- When a product has no official icon (it happens with new features), use a plain labelled tile in the supplier's accent colour and say so in the footer ("no official icon available").
- State the pack and version on every page footer.

## Finding an icon

`python3 scripts/fetch_icons.py find "Event Hubs"` searches the installed packs (after download) by file name and returns paths. Icon file names change between versions; search by key words ("event", "hub") if the full name fails.

## Using icons in draw.io

Insert the SVG (Arrange → Insert → Image, or drag the file in). Keep it embedded so the `.drawio` file is self-contained. Set the image to keep its aspect ratio. Use the same size for all service icons on a page (for example 48 × 48 px on A3, 40 × 40 on A4).
