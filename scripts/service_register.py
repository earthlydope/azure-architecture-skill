#!/usr/bin/env python3
"""Dated service register: every service, feature and SKU in a design, with its checked status and source.

  init  --out register.csv --from <files...>   seed rows from services named in diagrams/documents
  check register.csv [--today YYYY-MM-DD] [--max-age-days 30] [--contract-end YYYY-MM-DD] [--production]
  md    register.csv                            print a Markdown table for a report

Statuses: GA, Preview, Retiring, Retired, Unknown. A row is only 'done' when status, source_url and checked_on are filled.
Why: Azure status is per feature, SKU and region, and changes monthly. Claims such as 'generally available' need a dated source."""
import argparse, csv, datetime, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import find_services, read_text, drawio_pages, load_catalogue

COLS = ["service", "feature_or_sku", "category", "role_in_design", "status", "source_url", "page_date", "checked_on",
        "regions_required", "region_available", "retirement_date", "current_name_note", "critical_path", "decision_or_risk",
        "icon_file", "icon_pack_version"]
STATUSES = {"GA", "Preview", "Retiring", "Retired", "Unknown"}


def cmd_init(a):
    text, labels = "", []
    for f in a.files:
        text += "\n" + read_text(f)
        if f.lower().endswith(".drawio"):
            labels += [c["label"] for _, cells in drawio_pages(f) for c in cells if c["label"]]
    found = find_services(text, labels)
    rows = []
    if os.path.exists(a.out) and not a.overwrite:
        sys.exit(f"{a.out} exists; use --overwrite or choose another name")
    for name, info in sorted(found.items(), key=lambda kv: (kv[1]["category"], kv[0])):
        note = ("old name used: " + ", ".join(info["old_names"])) if info["old_names"] else ""
        rows.append({c: "" for c in COLS} | {"service": name, "category": info["category"], "status": "Unknown",
                                             "regions_required": a.regions, "current_name_note": note, "critical_path": "yes"})
    with open(a.out, "w", newline="", encoding="utf8") as f:
        w = csv.DictWriter(f, COLS); w.writeheader(); w.writerows(rows)
    print(f"wrote {a.out}: {len(rows)} services detected. Now split products into the features/SKUs you rely on, "
          f"and check each with learn_lookup.py. Status starts as Unknown on purpose.")


def load(path):
    with open(path, newline="", encoding="utf8") as f:
        return list(csv.DictReader(f))


def cmd_check(a):
    today = datetime.date.fromisoformat(a.today) if a.today else datetime.date.today()
    end = datetime.date.fromisoformat(a.contract_end) if a.contract_end else None
    rows = load(a.register)
    issues = []
    for i, r in enumerate(rows, start=2):
        name = r.get("service", "") + (f" / {r['feature_or_sku']}" if r.get("feature_or_sku") else "")
        st = (r.get("status") or "").strip()
        crit = (r.get("critical_path") or "").strip().lower() in ("yes", "y", "true", "1")
        def add(sev, msg): issues.append((sev, i, name, msg))
        if st not in STATUSES:
            add("HIGH", f"status '{st}' is not one of {sorted(STATUSES)}")
        if st in ("Unknown", ""):
            add("HIGH", "status unknown: check it before any claim is made")
        if st == "Preview" and crit:
            add("HIGH" if a.production else "MEDIUM", "preview feature on the critical path: record a decision and a fallback")
        if st == "Retired":
            add("HIGH", "retired: replace it")
        if st != "Unknown" and not r.get("source_url"):
            add("HIGH", "no source URL for the status")
        co = r.get("checked_on", "").strip()
        if st != "Unknown":
            if not co:
                add("HIGH", "no checked_on date")
            else:
                try:
                    age = (today - datetime.date.fromisoformat(co)).days
                    if age > a.max_age_days:
                        add("MEDIUM", f"status checked {age} days ago (> {a.max_age_days}): re-check")
                except ValueError:
                    add("MEDIUM", f"checked_on '{co}' is not YYYY-MM-DD")
        rd = r.get("retirement_date", "").strip()
        if rd:
            try:
                rdd = datetime.date.fromisoformat(rd)
                if rdd <= today:
                    add("HIGH", f"retirement date {rd} has passed")
                elif end and rdd <= end:
                    add("HIGH", f"retires {rd}, before the contract ends {end}: plan the replacement")
            except ValueError:
                add("LOW", f"retirement_date '{rd}' is not YYYY-MM-DD")
        if r.get("regions_required") and (r.get("region_available") or "").strip().lower() not in ("yes", "y", "true"):
            add("HIGH" if crit else "MEDIUM", f"availability in {r['regions_required']} not confirmed")
        if r.get("current_name_note", "").startswith("old name"):
            add("MEDIUM", r["current_name_note"] + ": use the current name")
        if not r.get("icon_file"):
            add("LOW", "no icon file recorded")
    order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
    issues.sort(key=lambda x: (order[x[0]], x[1]))
    print(f"Register {a.register}: {len(rows)} rows, checked against {today}")
    for sev, line, name, msg in issues:
        print(f"{sev:6} row {line:3}  {name}: {msg}")
    counts = {s: sum(1 for x in issues if x[0] == s) for s in order}
    print(f"\nHIGH {counts['HIGH']}  MEDIUM {counts['MEDIUM']}  LOW {counts['LOW']}")
    ga = sum(1 for r in rows if r.get("status") == "GA" and r.get("source_url") and r.get("checked_on"))
    print(f"GA with dated source: {ga}/{len(rows)}. "
          + ("A blanket 'all services are generally available' claim is supportable." if ga == len(rows) and rows
             else "Do NOT claim that all services are generally available."))
    sys.exit(1 if counts["HIGH"] and a.strict else 0)


def cmd_md(a):
    rows = load(a.register)
    cols = ["service", "feature_or_sku", "status", "region_available", "checked_on", "source_url", "decision_or_risk"]
    print("| " + " | ".join(c.replace("_", " ").capitalize() for c in cols) + " |")
    print("|" + "---|" * len(cols))
    for r in rows:
        print("| " + " | ".join((r.get(c) or "").replace("|", "/") for c in cols) + " |")


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = ap.add_subparsers(dest="cmd", required=True)
p = sub.add_parser("init"); p.add_argument("--out", required=True); p.add_argument("--from", dest="files", nargs="+", required=True)
p.add_argument("--regions", default="", help="regions every service must be in, e.g. 'UK South; UK West'")
p.add_argument("--overwrite", action="store_true"); p.set_defaults(fn=cmd_init)
p = sub.add_parser("check"); p.add_argument("register"); p.add_argument("--today"); p.add_argument("--max-age-days", type=int, default=30)
p.add_argument("--contract-end"); p.add_argument("--production", action="store_true", help="treat preview on critical path as HIGH")
p.add_argument("--strict", action="store_true", help="exit 1 when HIGH issues exist"); p.set_defaults(fn=cmd_check)
p = sub.add_parser("md"); p.add_argument("register"); p.set_defaults(fn=cmd_md)
a = ap.parse_args(); a.fn(a)
