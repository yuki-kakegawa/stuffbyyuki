# Set up email subscribe (Brevo)

The live WordPress site uses **Brevo** (formerly Sendinblue) for “Subscribe to the blog,” via a [sibforms.com](https://sibforms.com) iframe. The Astro site embeds that same form so new subscribers keep going into your existing Brevo list.

## How it works

1. The Subscribe section is a compact email + button form (same look as before).
2. Submissions `POST` to your Brevo form URL (`sibforms.com`) — the same list as WordPress.
3. Brevo shows its confirmation / thank-you page and stores the subscriber.

The form URL is set in `src/consts.ts` as `BREVO_FORM_URL` (copied from the WordPress sidebar widget). Override anytime with:

```bash
PUBLIC_BREVO_FORM_URL=https://fe6a5519.sibforms.com/serve/...
```

On Cloudflare Pages, add the same env var if you use the override.

## Notes

- RSS still works at `/rss.xml` as a fallback.
- Manage subscribers and campaigns in your [Brevo](https://app.brevo.com) account.
- If you recreate the form in Brevo, paste the new iframe `src` into `PUBLIC_BREVO_FORM_URL` or `consts.ts`.
