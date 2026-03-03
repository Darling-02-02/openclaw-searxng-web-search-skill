---
name: searxng-web-search
description: Use a local SearXNG instance (self-hosted) for free web search; returns titles, URLs, and snippets to cite sources in reports.
metadata: {"clawdbot":{"emoji":"🔎","requires":{"local":["SearXNG running (default: http://localhost:8088)"]}}}
---

# SearXNG Web Search (Local)

Use this when you need **real web links** but the built-in `web_search` (Brave) is not configured.

## Endpoint
Default: `http://localhost:8088/search`

## Quick commands

```bash
# 1) Basic search (prints top 10 as JSON lines)
python scripts/searxng_search.py "中国 稳增长" 

# 2) Limit + categories + language
python scripts/searxng_search.py "AI Agent 评测" --limit 5 --categories general --language zh-CN

# 3) Next page
python scripts/searxng_search.py "中国 稳增长" --start 10
```

## Output
Each result includes: `title`, `url`, `snippet`, `engines`.

## Notes
- If JSON returns 403, ensure `settings.yml` allows `json` in `search.formats`.
- Prefer citing 2-4 links from official / primary sources when possible.
