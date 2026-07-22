# Stuff by Yuki

Personal blog of Yuki Kakegawa — data tools, engineering notes, and perspectives.

**Live domain:** [stuffbyyuki.com](https://stuffbyyuki.com)  
**Stack:** Astro → Cloudflare Pages (free) · Markdown posts · Giscus · Brevo · Web3Forms

## Quick start

```bash
npm install
cp .env.example .env   # optional: fill newsletter / contact / comments keys
npm run dev
```

## Writing a post

1. Add `src/content/posts/my-slug.md` with frontmatter (`title`, `description`, `pubDate`, `category`, `tags`)
2. Put images in `public/images/posts/my-slug/`
3. Push to GitHub — Cloudflare Pages deploys automatically

Categories: `data-engineering` | `perspectives`

## Migration

Posts were imported from the WordPress REST API via `scripts/migrate_wordpress.py`.
To re-run from a saved export:

```bash
python3 -m venv .venv && .venv/bin/pip install markdownify beautifulsoup4 lxml
.venv/bin/python scripts/migrate_wordpress.py --from-json tmp/wp/all-posts.json
```

## Go live / DNS cutover

See [CUTOVER.md](./CUTOVER.md) for Cloudflare Pages setup, Giscus, domain pointing, and retiring WordPress.

## Email subscribe

See [SUBSCRIBE.md](./SUBSCRIBE.md) to connect the Subscribe form via Brevo (same list as WordPress).
