#!/usr/bin/env python3
"""Scout GitHub for recent, useful projects: AI tools, free resources, agent skills.

Stdlib only. No token required for light use; set GITHUB_TOKEN to raise
the search rate limit. Output is Markdown by default, JSON with --format json.
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import date, timedelta

LANES = {
    "AI tools": "ai tool",
    "Free resources": "free api",
    "Agent skills": "agent skill",
}

API = "https://api.github.com/search/repositories"


def search(query, since, min_stars, per_page):
    q = f"{query} created:>={since} stars:>={min_stars} archived:false fork:false"
    url = API + "?" + urllib.parse.urlencode(
        {"q": q, "sort": "stars", "order": "desc", "per_page": per_page}
    )
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp).get("items", [])


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--days", type=int, default=2, help="only repos created in the last N days")
    ap.add_argument("--min-stars", type=int, default=10)
    ap.add_argument("--per-lane", type=int, default=5, help="max results per lane")
    ap.add_argument("--query", help="single custom query instead of the three lanes")
    ap.add_argument("--seen", help="file of owner/repo lines already sent; those are skipped")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    args = ap.parse_args()

    seen = set()
    if args.seen and os.path.exists(args.seen):
        with open(args.seen) as f:
            seen = {line.strip().lower() for line in f if line.strip()}

    since = (date.today() - timedelta(days=args.days)).isoformat()
    lanes = {"Results": args.query} if args.query else LANES

    out = {}
    for lane, query in lanes.items():
        try:
            items = search(query, since, args.min_stars, args.per_lane * 2)
        except Exception as e:  # rate limit, network, etc. — report, don't crash the digest
            print(f"warning: search failed for {lane!r}: {e}", file=sys.stderr)
            items = []
        picked = []
        for it in items:
            if it["full_name"].lower() in seen:
                continue
            picked.append({
                "repo": it["full_name"],
                "url": it["html_url"],
                "description": it.get("description") or "",
                "stars": it["stargazers_count"],
                "language": it.get("language"),
                "created_at": it["created_at"][:10],
                "pushed_at": it["pushed_at"][:10],
                "license": (it.get("license") or {}).get("spdx_id"),
            })
            if len(picked) >= args.per_lane:
                break
        out[lane] = picked

    if args.format == "json":
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return
    for lane, items in out.items():
        print(f"## {lane}\n")
        if not items:
            print("(nothing new worth sending)\n")
        for it in items:
            print(f"- [{it['repo']}]({it['url']}) — {it['description']} "
                  f"({it['stars']}★, created {it['created_at']}, "
                  f"license {it['license'] or 'none stated'})")
        print()


if __name__ == "__main__":
    main()
