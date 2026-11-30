# Stuff by Yuki

Personal blog of Yuki Kakegawa — data tools, engineering notes, and perspectives.

**Live domain:** [stuffbyyuki.com](https://stuffbyyuki.com)  
**Stack:** Astro → Cloudflare Workers (free) · Markdown posts · Giscus · Brevo

## Quick start

```bash
npm install
cp .env.example .env   # optional: fill comments (Giscus) keys
npm run dev
```

## Writing a post

See [POSTING.md](./POSTING.md).

## Migration

Posts were imported from the WordPress REST API via `scripts/migrate_wordpress.py`.
To re-run from a saved export:

```bash
python3 -m venv .venv && .venv/bin/pip install markdownify beautifulsoup4 lxml
.venv/bin/python scripts/migrate_wordpress.py --from-json tmp/wp/all-posts.json
```

## Go live / DNS cutover

See [CUTOVER.md](./CUTOVER.md) for Cloudflare setup, Giscus, domain pointing, and retiring WordPress.

## Email subscribe

See [SUBSCRIBE.md](./SUBSCRIBE.md) to connect the Subscribe form via Brevo (same list as WordPress).
