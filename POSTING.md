# Writing and editing posts

Every post is one Markdown file in `src/content/posts/`. Pushing to `main` on GitHub publishes
it: Cloudflare rebuilds the site in about two minutes.

## Add a post

1. **Pick a slug.** It becomes the URL: `my-new-post` → `stuffbyyuki.com/my-new-post/`.
   Lowercase words joined by hyphens. Don't change it after publishing.

2. **Create `src/content/posts/my-new-post.md`:**

   ~~~markdown
   ---
   title: "My New Post"
   description: "One or two sentences. Shows on post cards, in Google results, and in link previews."
   pubDate: 2026-12-01
   category: "data-engineering"
   tags: ["polars"]
   heroImage: "/images/posts/my-new-post/hero.jpg"
   draft: false
   ---
   ![](/images/posts/my-new-post/hero.jpg)

   Photo by [Name](https://unsplash.com/@name) on Unsplash

   Your first paragraph…

   ## A section heading

   ```python
   import polars as pl
   ```
   ~~~

   - `category` is one of `data-engineering`, `analytics`, or `perspectives`.
   - `heroImage` is optional. It's used for the post card thumbnail and link previews. To also
     show it at the top of the post, repeat it as the first image (as above).
   - A line starting with `Photo by` or `Photo on` right under an image is styled as a caption.
   - Give code blocks a language (`python`, `sql`, `bash`…) for syntax colors. Every code block
     gets a Copy button automatically.

3. **Add images** to `public/images/posts/my-new-post/` and reference them as
   `/images/posts/my-new-post/file.png`. Then run:

   ```bash
   npm run images
   ```

   This shrinks large images and makes the post card thumbnail. Run it again whenever you add
   images or change a hero image.

4. **Preview:** `npm run dev`, then open http://localhost:4321/my-new-post/.

5. **Publish:**

   ```bash
   git add -A
   git commit -m "New post: My New Post"
   git push
   ```

   The post appears on the home page, its category page, the Archive, the RSS feed, and
   yukikakegawa.me's Writing section (after its next daily rebuild).

   Subscribers are **not** emailed automatically. Send the post from Brevo yourself, or set up
   an RSS campaign in Brevo pointing at `https://stuffbyyuki.com/rss.xml`.

## Edit a post

Change the file, then commit and push. For a meaningful update, add
`updatedDate: 2026-12-15` to the frontmatter so the post shows "Updated …".

For a quick typo fix you can skip the local setup: open the file on GitHub, click the pencil
icon, edit, and commit. Cloudflare deploys it the same way.

## Drafts

Set `draft: true` to keep a post off the site while you work on it. Drafts don't appear
anywhere, including the preview.

## Rename or remove a post

Changing a slug or deleting a post breaks links people have saved. Add a line to
`public/_redirects` so the old URL still goes somewhere:

```
/old-slug/  /new-slug/  301
```
