# Deployment / DNS cutover checklist for stuffbyyuki.com
#
# The site is ready to deploy. DNS cutover is manual (you control the domain registrar
# and WordPress host). Follow these steps when you are ready to go live.

## 1. Push to GitHub

```bash
cd ~/stuffbyyuki
git remote add origin git@github.com:StuffbyYuki/stuffbyyuki.git   # create repo first
git push -u origin main
```

Enable **Discussions** on the repo (Settings → General → Features → Discussions).
Then open https://giscus.app, select the repo + Discussions category, and copy
`repoId` / `categoryId` into Cloudflare Pages environment variables (or `.env`).

## 2. Deploy on Cloudflare Pages (free)

1. Cloudflare Dashboard → Workers & Pages → Create → Pages → Connect to Git
2. Select `StuffbyYuki/stuffbyyuki`
3. Build settings:
   - Framework preset: Astro
   - Build command: `npm run build`
   - Build output directory: `dist`
   - Node version: `22` (or set env `NODE_VERSION=22`)
4. Add environment variables (optional until accounts are ready):
   - `PUBLIC_BREVO_FORM_URL` (optional — default already matches the live WP form)
   - `PUBLIC_WEB3FORMS_KEY`
   - `PUBLIC_GISCUS_REPO` / `PUBLIC_GISCUS_REPO_ID` / `PUBLIC_GISCUS_CATEGORY` / `PUBLIC_GISCUS_CATEGORY_ID`
5. Deploy and confirm the `*.pages.dev` preview URL looks correct

## 3. Point stuffbyyuki.com at Cloudflare

1. In Cloudflare Pages → Custom domains → add `stuffbyyuki.com` and `www.stuffbyyuki.com`
2. Either:
   - Move DNS to Cloudflare nameservers (recommended), or
   - At your current registrar, set CNAME/ALIAS records as Cloudflare instructs
3. Wait for HTTPS to become Active
4. Spot-check key URLs:
   - https://stuffbyyuki.com/
   - https://stuffbyyuki.com/duckdb-vs-polars-which-one-is-faster/
   - https://stuffbyyuki.com/perspectives/
   - https://stuffbyyuki.com/contact/
   - https://stuffbyyuki.com/rss.xml

## 4. SEO after cutover

1. Google Search Console → submit `https://stuffbyyuki.com/sitemap-index.xml`
2. Monitor Coverage / 404s for a week (`public/_redirects` covers common WP paths)

## 5. Retire WordPress (only after verifying)

1. Keep a final Tools → Export (WXR) backup + media zip offline
2. Cancel the WordPress hosting plan
3. Keep the domain registration active (only ongoing cost)

## Local preview

```bash
npm install
npm run dev
```
