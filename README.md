# searxng-web-search (OpenClaw Skill)

A small OpenClaw skill + script to query a **local self-hosted SearXNG** instance and return search results (title/url/snippet) for citing sources.

## What this is

- `SKILL.md` — the OpenClaw skill description & usage notes
- `scripts/searxng_search.py` — a small CLI that queries `http://localhost:8088/search?...&format=json`

## Requirements

- Python 3
- A running SearXNG instance with JSON enabled in `settings.yml`:

```yml
search:
  formats:
    - html
    - json
```

## Usage

```bash
python scripts/searxng_search.py "稳增长 政策 落地" --limit 5 --language zh-CN
```

Each line is a JSON object with:
- `title`
- `url`
- `snippet`
- `engines`

## Install into OpenClaw

Copy this folder into your OpenClaw workspace:

```text
<workspace>/skills/searxng-web-search/
```

Then use the script directly, or let your agent call it during report generation.

## License

MIT
