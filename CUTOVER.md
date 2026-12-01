# Moving stuffbyyuki.com to Cloudflare

Same setup as yukikakegawa.me and oremdata.com: the site runs as a Cloudflare **Worker**
built from GitHub, DNS moves to Cloudflare, and the domain stays registered at Namecheap.

What's different this time: stuffbyyuki.com has **live email records** (Zoho Mail and Brevo).
They must be in Cloudflare before the nameservers switch, or email breaks.

Current records at Namecheap (checked Nov 29, 2026):

| Type  | Name               | Value                                            | Keep? |
| ----- | ------------------ | ------------------------------------------------ | ----- |
| A     | @                  | 63.250.43.134 and 63.250.43.135 (WordPress host) | Until step 6 |
| CNAME | www                | stuffbyyuki.com                                  | Replaced in step 6 |
| MX    | @                  | mx.zoho.com (10), mx2.zoho.com (20), mx3.zoho.com (10) | Yes |
| TXT   | @                  | `v=spf1 include:zohomail.com ~all`               | Yes |
| TXT   | @                  | `brevo-code:bd069c63d45e1650715198a8efd338b6`    | Yes |
| TXT   | zmail._domainkey   | Zoho DKIM key (`v=DKIM1; k=rsa; p=…`)           | Yes |
| TXT   | mail._domainkey    | Brevo DKIM key (`k=rsa;p=…`)                    | Yes |
| TXT   | _dmarc             | `v=DMARC1; p=none; rua=mailto:rua@dmarc.brevo.com` | Yes |

**Do not delete anything at Namecheap.** Last time, deleting records there before the
nameserver switch took the site offline. Namecheap's records stop mattering on their own once
the nameservers point to Cloudflare.

## 1. Put the code on GitHub

The repo is `yuki-kakegawa/stuffbyyuki`. It must be **public** for comments (Giscus) to work.

```bash
cd ~/stuffbyyuki
git checkout main && git merge restyle
gh repo create yuki-kakegawa/stuffbyyuki --public --source . --push
```

## 2. Create the Worker

1. Cloudflare → **Workers & Pages** → **Create** → **Import a repository** → pick `stuffbyyuki`.
2. Project name: `stuffbyyuki`. Build command: `npm run build`. Keep the suggested deploy command.
3. Under build variables, add `NODE_VERSION` = `22`.
4. Deploy, then open `https://stuffbyyuki.yuki-e90.workers.dev` and click around: home, a post,
   Archive, About, Contact, and a subscribe test with your own email.

## 3. Add the domain to Cloudflare

1. Cloudflare → **Add a domain** → `stuffbyyuki.com` → **Free** plan → let it scan records.
2. Compare the scanned list against the table above. Add anything missing (most likely the
   `_domainkey` TXT records). Copy full values from Namecheap → Advanced DNS.
3. Set the two **A** records and **www** to **DNS only** (grey cloud) for now, so WordPress keeps
   serving during the switch.

## 4. Switch nameservers

Namecheap → Domain List → stuffbyyuki.com → **Nameservers** → **Custom DNS** → enter the two
nameservers Cloudflare shows (probably `camilo.ns.cloudflare.com` and `sonia.ns.cloudflare.com`,
same as your other domains). Wait for Cloudflare to say the domain is **Active**. That usually
takes minutes, occasionally a few hours.

## 5. Check email before touching the website

Send an email to your stuffbyyuki.com address from another account, and reply from Zoho.
If either fails, compare Cloudflare's MX/TXT records with the table above.

## 6. Swap WordPress for the new site

Do these back to back (the site is unreachable for about a minute in between):

1. Cloudflare → stuffbyyuki.com → **DNS** → delete the two **A** records and the **www** CNAME.
2. Workers & Pages → `stuffbyyuki` → **Settings** → **Domains & Routes** → **Add** →
   **Custom domain** → `stuffbyyuki.com`.
3. DNS → add **CNAME** `www` → `stuffbyyuki.com`, **Proxied** (orange cloud).
4. **Rules** → **Redirect Rules** → template **Redirect from WWW to root** → deploy as is.
5. **SSL/TLS** → **Edge Certificates** → turn on **Always Use HTTPS**.

## 7. Verify

- https://stuffbyyuki.com/ and a post, e.g. https://stuffbyyuki.com/duckdb-vs-polars-which-one-is-faster/
- http://www.stuffbyyuki.com/ should land on https://stuffbyyuki.com/
- Old WordPress links: https://stuffbyyuki.com/category/python/ → Data Engineering,
  https://stuffbyyuki.com/feed/ → RSS
- yukikakegawa.me's Writing section still shows blog posts after its next daily rebuild
  (its feed URL `/feed/` now redirects to `/rss.xml`)

If your browser still shows WordPress, it's a stale DNS cache:
`sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder`

## 8. After launch

- **Google Search Console**: submit `https://stuffbyyuki.com/sitemap-index.xml`, then check for
  404s over the next week. Add any old URLs that should redirect to `public/_redirects`.
- **Comments**: repo Settings → General → Features → turn on **Discussions**. At
  https://giscus.app, enter `yuki-kakegawa/stuffbyyuki`, pick the **Announcements** category,
  and copy `data-repo-id` and `data-category-id`. In the Worker's build variables, add
  `PUBLIC_GISCUS_REPO_ID` and `PUBLIC_GISCUS_CATEGORY_ID`, then redeploy.
- **Retire WordPress** after a week or two of everything working: take a final export
  (Tools → Export) and a media backup, then cancel the Namecheap **hosting** plan only. Keep the
  domain registration, and keep Zoho Mail (it's separate from the hosting).


## If Git builds stop working (e.g. after a GitHub username change)

Cloudflare’s GitHub App may still point at the old username. Fix both sides:

1. GitHub → **Settings** → **Applications** → **Installed GitHub Apps** → **Cloudflare Workers and Pages** → **Configure**
2. Under Repository access, include `yuki-kakegawa/stuffbyyuki` (and your other site repos).
3. Cloudflare → Workers & Pages → `stuffbyyuki` → **Settings** → **Build** → disconnect/reconnect the repo as `yuki-kakegawa/stuffbyyuki`.
4. Add build variables:
   - `NODE_VERSION` = `22`
   - `PUBLIC_GISCUS_REPO` = `yuki-kakegawa/stuffbyyuki`
   - `PUBLIC_GISCUS_REPO_ID` = `R_kgDOWBifcw`
   - `PUBLIC_GISCUS_CATEGORY` = `Announcements`
   - `PUBLIC_GISCUS_CATEGORY_ID` = `DIC_kwDOWBifc84DMXsc`
5. Trigger a new build from `main` (or push a commit).

### Deploy from your laptop (works even when Git builds are broken)

```bash
cd ~/stuffbyyuki
cp .env.example .env   # once; already has the Giscus IDs
npm install
npx wrangler login     # once
npm run deploy
```
