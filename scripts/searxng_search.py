#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import json
import os
import sys
import urllib.parse
import urllib.request


def fetch_json(url: str, timeout: int = 30):
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "Mozilla/5.0 (OpenClaw; searxng_search.py)",
        },
        method="GET",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = resp.read()
    return json.loads(data.decode("utf-8", errors="replace"))


def main():
    # Ensure UTF-8 output on Windows consoles (avoid gbk UnicodeEncodeError)
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    ap = argparse.ArgumentParser(description="Query local SearXNG and print results")
    ap.add_argument("query", help="search query")
    ap.add_argument("--base", default=os.environ.get("SEARXNG_BASE", "http://localhost:8088"), help="base URL, default http://localhost:8088")
    ap.add_argument("--start", type=int, default=0, help="pagination offset")
    ap.add_argument("--limit", type=int, default=10, help="max results to print")
    ap.add_argument("--categories", default="general", help="comma-separated categories (default: general)")
    ap.add_argument("--language", default="auto", help="language code, e.g. zh-CN")
    ap.add_argument("--timeout", type=int, default=30, help="timeout seconds")
    args = ap.parse_args()

    q = args.query
    params = {
        "q": q,
        "format": "json",
        "categories": args.categories,
        "language": args.language,
    }

    # SearXNG uses paging; some instances accept "pageno" but JSON provides results directly.
    # We'll approximate paging with the instance's internal paging by adding "pageno".
    # start=0 -> pageno=1, start=10 -> pageno=2 ... (10 results/page assumption)
    if args.start and args.start > 0:
        params["pageno"] = str(args.start // 10 + 1)

    url = args.base.rstrip("/") + "/search?" + urllib.parse.urlencode(params, safe=":/")

    payload = fetch_json(url, timeout=args.timeout)
    results = payload.get("results", [])

    out = []
    for r in results[: args.limit]:
        out.append(
            {
                "title": r.get("title"),
                "url": r.get("url"),
                "snippet": r.get("content"),
                "engines": r.get("engines"),
            }
        )

    # Print one JSON object per line for easy piping/grepping.
    for item in out:
        print(json.dumps(item, ensure_ascii=False))


if __name__ == "__main__":
    sys.exit(main())
