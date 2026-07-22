# Set up email subscribe (Buttondown)

The site already has a **Subscribe** button (home hero + nav) and a subscribe form at `#subscribe`. Wire it to a free Buttondown account like this:

## 1. Create a Buttondown account

1. Go to [https://buttondown.com](https://buttondown.com) and sign up (free tier is fine to start).
2. Create your newsletter / publication.
3. Note your **username** — it appears in your Buttondown URL, e.g. `https://buttondown.com/yourname` → username is `yourname`.

## 2. Add the username to the site

**Locally** — create `.env` in the project root (copy from `.env.example`):

```bash
PUBLIC_BUTTONDOWN_USERNAME=yourname
```

Restart `npm run dev` after changing `.env`.

**On Cloudflare Pages** — Project → **Settings** → **Environment variables**:

| Name | Value |
|------|--------|
| `PUBLIC_BUTTONDOWN_USERNAME` | `yourname` |

Redeploy so the build picks it up.

## 3. Confirm it works

1. Open the site → click **Subscribe** (or scroll to the form).
2. Submit a test email.
3. Check Buttondown for the new subscriber / confirmation flow.

## Notes

- Until the env var is set, the form shows but stays disabled, with an RSS fallback.
- RSS always works at `/rss.xml` even without Buttondown.
- `PUBLIC_` vars are embedded at **build** time — changing them requires a new deploy.
