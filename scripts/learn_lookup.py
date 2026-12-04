#!/usr/bin/env python3
"""Look up a service or feature on Microsoft Learn and report status wording with page dates.

  python3 learn_lookup.py "Event Hubs geo-replication"
  python3 learn_lookup.py --url https://learn.microsoft.com/azure/event-hubs/geo-replication
  python3 learn_lookup.py "virtual network" --path stream-analytics --top 3
  python3 learn_lookup.py "Stream Analytics virtual network" --top 5 --json

For each page it prints the title, URL, page date (ms.date), and sentences that mention preview, general availability,
retirement, deprecation or 'not supported'. It does not decide the status for you: read the sentences, open the page if
unsure, and record status, URL and today's date in the service register. No page found or no wording found = Unknown."""
import argparse, datetime, html, json, re, sys, urllib.parse, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (architecture-review script)"}
PAT = re.compile(r"[^.]{0,220}\b(preview|generally available|general availability|\bGA\b|retire[sd]?|retirement|deprecat\w*|"
                 r"end of support|not supported|isn't supported|is not available|limitation)\b[^.]{0,220}\.", re.I)


def get(url, timeout=25):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf8", "ignore")


STOP = {"azure", "microsoft", "the", "and", "for", "with", "of", "in", "to", "a", "on"}


def search(q, top, path=None):
    """Learn's own ranking favours big landing pages, so fetch more results and re-rank by how many query words
    appear in the URL path and title (a page about the feature usually has them in its URL)."""
    u = "https://learn.microsoft.com/api/search?" + urllib.parse.urlencode({"search": q, "locale": "en-us", "$top": 25})
    d = json.loads(get(u))
    words = [w for w in re.findall(r"[a-z0-9]+", q.lower()) if w not in STOP]
    res = []
    for i, r in enumerate(d.get("results", [])):
        url, title = r.get("url") or "", (r.get("title") or "")
        path = url.lower().replace("-", " ").replace("/", " ")
        score = sum(2 for w in words if w in path) + sum(1 for w in words if w in title.lower()) - i * 0.05
        if "/training/" in url or "/answers/" in url:
            score -= 3
        res.append((score, title, url, (r.get("lastUpdatedDate") or "")[:10]))
    if path:
        res = [r for r in res if path.lower() in r[2].lower()]
    res.sort(key=lambda x: -x[0])
    return [(t, u, d) for _, t, u, d in res[:top]]


def inspect(url, maxhits):
    s = get(url)
    title = re.search(r"<title>([^<]+)", s)
    msdate = re.search(r'name="ms\.date" content="([^"]+)"', s) or re.search(r'ms\.date" content="([^"]+)', s)
    main = re.search(r"<main.*?</main>", s, re.S)
    body = re.sub(r"<script.*?</script>|<style.*?</style>", " ", main.group(0) if main else s, flags=re.S)
    body = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", body)))
    hits, seen = [], set()
    for m in PAT.finditer(body):
        t = m.group(0).strip()
        k = t.lower()[:120]
        if k not in seen:
            seen.add(k); hits.append(t)
        if len(hits) >= maxhits:
            break
    in_title = bool(title and re.search(r"preview", title.group(1), re.I))
    return {"url": url, "title": html.unescape(title.group(1)) if title else "", "page_date": (msdate.group(1)[:10] if msdate else ""),
            "preview_in_title": in_title, "status_sentences": hits}


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("query", nargs="?")
ap.add_argument("--url", action="append", help="inspect this page directly (repeatable)")
ap.add_argument("--top", type=int, default=3, help="pages to open from the search (default 3)")
ap.add_argument("--path", help="keep only results whose URL contains this, e.g. stream-analytics or fabric/real-time-intelligence")
ap.add_argument("--hits", type=int, default=6, help="max status sentences per page")
ap.add_argument("--json", action="store_true")
a = ap.parse_args()
if not a.query and not a.url:
    ap.error("give a query or --url")
out = {"checked_on": datetime.date.today().isoformat(), "query": a.query, "pages": []}
urls = list(a.url or [])
if a.query:
    try:
        res = search(a.query, max(a.top, 5), a.path)
        if not res and a.path:
            res = search(a.query + " " + a.path.replace("-", " ").replace("/", " "), max(a.top, 5), a.path)
    except Exception as e:
        sys.exit(f"search failed: {e}")
    if not a.json:
        print(f"Search '{a.query}' on Microsoft Learn ({out['checked_on']}):")
        for t, u, d in res:
            print(f"  - {t} | {u} | updated {d}")
    urls += [u for _, u, _ in res[:a.top] if u]
    if not res:
        print("No matching Learn search result. Learn's search does not index every product well: run a web search for "
              f"'site:learn.microsoft.com {a.query}', then rerun with --url <page>.")
for u in urls:
    try:
        out["pages"].append(inspect(u, a.hits))
    except Exception as e:
        out["pages"].append({"url": u, "error": str(e)})
if a.json:
    print(json.dumps(out, indent=1))
else:
    for p in out["pages"]:
        print(f"\n== {p.get('title','')}\n   {p['url']}\n   page date: {p.get('page_date','?')}"
              + ("   [PREVIEW in title]" if p.get("preview_in_title") else ""))
        if p.get("error"):
            print("   error:", p["error"])
        for t in p.get("status_sentences", []):
            print("   >", t[:400])
        if not p.get("error") and not p.get("status_sentences"):
            print("   (no preview / retirement / GA wording found on this page: not proof of GA; check Azure Updates)")
    print("\nRecord: status, source URL, page date and today's date in the service register.")
