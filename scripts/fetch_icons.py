#!/usr/bin/env python3
"""Find, download and search the latest official Microsoft architecture icon packs.

  python3 fetch_icons.py check                 # read the official pages, report newest pack, version, size, page date
  python3 fetch_icons.py download --pack azure --yes   # download + unzip into assets/icons/<pack>/<version>/ (ASK FIRST)
  python3 fetch_icons.py find "Event Hubs"     # search installed icons by name

Downloading is a file download: get the person's agreement first, quoting file name, source and size from 'check'.
Packs: azure, fabric, entra, powerplatform, dynamics, m365, all."""
import argparse, datetime, hashlib, html, io, json, os, re, sys, urllib.request, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ICONS = os.path.normpath(os.path.join(HERE, "..", "assets", "icons"))
MANIFEST = os.path.join(ICONS, "manifest.json")
UA = {"User-Agent": "Mozilla/5.0 (architecture icons check)"}
PAGES = {
    "azure": ("Azure Public Service Icons", "https://learn.microsoft.com/en-us/azure/architecture/icons/"),
    "fabric": ("Microsoft Fabric icons", "https://learn.microsoft.com/en-us/fabric/fundamentals/icons"),
    "entra": ("Microsoft Entra architecture icons", "https://learn.microsoft.com/en-us/entra/architecture/architecture-icons"),
    "powerplatform": ("Power Platform icons", "https://learn.microsoft.com/en-us/power-platform/guidance/icons"),
    "dynamics": ("Dynamics 365 icons", "https://learn.microsoft.com/en-us/dynamics365/get-started/icons"),
    "m365": ("Microsoft 365 architecture icons", "https://learn.microsoft.com/en-us/microsoft-365/solutions/architecture-icons-templates"),
}


def get(url, binary=False, timeout=60):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read()
    return data if binary else data.decode("utf8", "ignore")


def head_size(url):
    try:
        req = urllib.request.Request(url, headers=UA, method="HEAD")
        with urllib.request.urlopen(req, timeout=30) as r:
            n = r.headers.get("Content-Length")
            return int(n) if n else None
    except Exception:
        return None


def to_raw(url):
    # GitHub 'blob' links need the raw form to download
    m = re.match(r"https://github\.com/([^/]+)/([^/]+)/blob/(.+)", url)
    return f"https://raw.githubusercontent.com/{m.group(1)}/{m.group(2)}/{m.group(3)}" if m else url


def discover(pack):
    title, page = PAGES[pack]
    s = get(page)
    links = sorted(set(html.unescape(u) for u in re.findall(r'href="(https://[^"]+?\.zip)"', s)))
    if not links:
        links = sorted(set(re.findall(r"https://[^\"'\s<>]+?\.zip", s)))
    msdate = re.search(r'ms\.date" content="([^"]+)', s)

    def ver(u):
        m = re.search(r"[Vv](\d+(?:\.\d+)*)\.zip$", u) or re.search(r"(\d{4})", u)
        return tuple(int(x) for x in m.group(1).split(".")) if m else (0,)
    best = max(links, key=ver) if links else None
    version = None
    if best:
        m = re.search(r"[Vv](\d+(?:\.\d+)*)\.zip$", best)
        version = "V" + m.group(1) if m else re.sub(r"\.zip$", "", os.path.basename(best)).replace("%20", " ")
    return {"pack": pack, "title": title, "page": page, "page_date": msdate.group(1)[:10] if msdate else "",
            "download": best, "version": version, "all_links": links}


def load_manifest():
    if os.path.exists(MANIFEST):
        with open(MANIFEST) as f:
            return json.load(f)
    return {"packs": {}}


def cmd_check(a):
    man = load_manifest()
    packs = list(PAGES) if a.pack in (None, "all") else [a.pack]
    print(f"Official Microsoft icon packs, checked {datetime.date.today()}:")
    for p in packs:
        try:
            d = discover(p)
        except Exception as e:
            print(f"- {p}: could not read {PAGES[p][1]} ({e})"); continue
        size = head_size(to_raw(d["download"])) if d["download"] else None
        inst = man["packs"].get(p, {}).get("version")
        state = ("not installed" if not inst else ("installed, current" if inst == d["version"] else f"installed {inst}: OUT OF DATE"))
        print(f"- {d['title']}: {d['version'] or 'no zip link found'} | page dated {d['page_date'] or '?'} | {state}")
        print(f"    page: {d['page']}")
        if d["download"]:
            print(f"    file: {os.path.basename(d['download'])} | source: {d['download']}"
                  + (f" | size: {size/1e6:.1f} MB" if size else " | size: unknown"))
    print("\nTo install, ask the person first (file, source, size above), then: fetch_icons.py download --pack <name> --yes")


def cmd_download(a):
    if not a.yes:
        sys.exit("Refusing to download without --yes. Ask the person first: this downloads a file from Microsoft.")
    man = load_manifest()
    packs = list(PAGES) if a.pack == "all" else [a.pack]
    for p in packs:
        d = discover(p)
        if not d["download"]:
            print(f"{p}: no download link found on {d['page']}"); continue
        url = to_raw(d["download"])
        data = get(url, binary=True, timeout=300)
        dest = os.path.join(ICONS, p, re.sub(r"[^\w.\- ]", "_", d["version"] or "latest"))
        os.makedirs(dest, exist_ok=True)
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            for n in z.namelist():
                if n.endswith("/") or ".." in n or n.startswith("/"):
                    continue
                if not re.search(r"\.(svg|png)$", n, re.I):
                    continue
                out = os.path.join(dest, n)
                os.makedirs(os.path.dirname(out), exist_ok=True)
                with open(out, "wb") as f:
                    f.write(z.read(n))
        count = sum(len(fs) for _, _, fs in os.walk(dest))
        # some packs (Fabric) carry their real version as a folder inside the zip, e.g. v6.1.0
        inner = sorted({m.group(0) for dp, dn, _ in os.walk(dest) for d in dn for m in [re.fullmatch(r"v\d+(?:\.\d+)+", d)] if m})
        if inner and not re.fullmatch(r"V\d+(?:\.\d+)*", d["version"] or ""):
            d["version"] = inner[-1]
        my = re.search(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w* (\d{4})", d["version"] or "")
        if not inner and my:
            d["version"] = f"{my.group(1)} {my.group(2)}"
        man["packs"][p] = {"title": d["title"], "version": d["version"], "source": d["download"], "page": d["page"],
                           "page_date": d["page_date"], "downloaded_on": datetime.date.today().isoformat(),
                           "sha256": hashlib.sha256(data).hexdigest(), "path": os.path.relpath(dest, ICONS), "files": count}
        print(f"{p}: {d['version']} -> {dest} ({count} icon files)")
    os.makedirs(ICONS, exist_ok=True)
    with open(MANIFEST, "w") as f:
        json.dump(man, f, indent=1)
    print(f"manifest: {MANIFEST}")


def _stem(w):
    w = w.lower()
    for suf in ("ies", "es", "s", "y"):
        if len(w) > 4 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def cmd_find(a):
    """Rank icons by how many query words appear in the file name, ignoring separators (event_house = Eventhouse,
    one_lake = OneLake) and plural endings (Registries = Registry). SVG first; for Fabric, bigger item/colour icons first."""
    man = load_manifest()
    if not man["packs"]:
        sys.exit("No icon packs installed. Run 'check', ask the person, then 'download'.")
    words = [w for w in re.findall(r"[a-z0-9]+", a.name.lower()) if w not in ("azure", "microsoft", "the", "and")]
    if not words:
        words = re.findall(r"[a-z0-9]+", a.name.lower())
    full = "".join(words)
    need = max(1, len(words) - 1)
    hits = []
    for p, info in man["packs"].items():
        root = os.path.join(ICONS, info["path"])
        for dp, _, fs in os.walk(root):
            for f in fs:
                if a.svg_only and not f.lower().endswith(".svg"):
                    continue
                compact = re.sub(r"[^a-z0-9]", "", f.lower())
                score = sum(1 for w in words if _stem(w) in compact)
                if score < need:
                    continue
                if full in compact:
                    score += 2
                size = re.search(r"_(\d+)_(item|color|filled|regular)", f.lower())
                rank = (-score, 0 if f.lower().endswith(".svg") else 1, 1 if re.search(r"\bbw\b", f.lower()) else 0,
                        0 if size and size.group(2) in ("item", "color") else 1,
                        -(int(size.group(1)) if size else 0), len(f))
                hits.append((rank, p, info["version"], os.path.join(dp, f)))
    hits.sort()
    for _, p, v, path in hits[: a.limit]:
        print(f"{p} {v}: {path}")
    if not hits:
        print("No match. Try other words: icon names differ from product names (e.g. 'pubsub', 'kql', 'event house').")


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = ap.add_subparsers(dest="cmd", required=True)
p = sub.add_parser("check"); p.add_argument("--pack", choices=list(PAGES) + ["all"]); p.set_defaults(fn=cmd_check)
p = sub.add_parser("download"); p.add_argument("--pack", required=True, choices=list(PAGES) + ["all"]); p.add_argument("--yes", action="store_true")
p.set_defaults(fn=cmd_download)
p = sub.add_parser("find"); p.add_argument("name"); p.add_argument("--limit", type=int, default=8)
p.add_argument("--svg-only", action="store_true", default=True); p.set_defaults(fn=cmd_find)
a = ap.parse_args(); a.fn(a)
