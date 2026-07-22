#!/usr/bin/env python3
"""Migrate posts from local WP JSON export to Astro Markdown.

Usage:
  .venv/bin/python scripts/migrate_wordpress.py
  .venv/bin/python scripts/migrate_wordpress.py --from-json tmp/wp/all-posts.json
"""

from __future__ import annotations

import argparse
import html
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from bs4 import BeautifulSoup
import html2text

ROOT = Path(__file__).resolve().parents[1]
POSTS_DIR = ROOT / "src" / "content" / "posts"
IMAGES_DIR = ROOT / "public" / "images" / "posts"
MANIFEST = ROOT / "tmp" / "wp" / "image-manifest.json"
API = "https://stuffbyyuki.com/wp-json/wp/v2/posts"
SITE = "https://stuffbyyuki.com"
PERSPECTIVES = {"perspectives"}
ANALYTICS = {
    "tableau",
    "power-bi",
    "data-visualization",
    "makeover-monday",
    "workout-wednesday",
    "bi",
}

pending_images: list[dict] = []
DOWNLOAD = True


def fetch_json(url: str, retries: int = 5):
    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(
                url,
                headers={
                    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                    "Accept": "application/json",
                },
            )
            with urllib.request.urlopen(req, timeout=90) as resp:
                headers = {k.lower(): v for k, v in resp.headers.items()}
                return resp.read(), headers
        except Exception as e:
            last_err = e
            time.sleep(1.5 * (attempt + 1))
    raise last_err  # type: ignore[misc]


def fetch_all_posts() -> list[dict]:
    posts: list[dict] = []
    page = 1
    total_pages = None
    while True:
        url = f"{API}?per_page=10&page={page}&_embed=1&status=publish"
        try:
            body, headers = fetch_json(url)
        except urllib.error.HTTPError as e:
            if e.code in (400, 404):
                break
            raise
        batch = json.loads(body)
        if not batch:
            break
        posts.extend(batch)
        if total_pages is None:
            total_pages = int(headers.get("x-wp-totalpages", "1"))
        print(f"  fetched page {page}/{total_pages} ({len(posts)} posts)")
        if page >= total_pages:
            break
        page += 1
        time.sleep(1.0)
    return posts


def decode_entities(text: str) -> str:
    return html.unescape(text or "")


def category_for(post: dict) -> str:
    terms = post.get("_embedded", {}).get("wp:term", [[]])
    cats = terms[0] if terms else []
    slugs = {c.get("slug", "") for c in cats}
    if slugs & PERSPECTIVES:
        return "perspectives"
    if slugs & ANALYTICS:
        return "analytics"
    return "data-engineering"


def tags_for(post: dict) -> list[str]:
    terms = post.get("_embedded", {}).get("wp:term", [[], []])
    tags = []
    for group in terms:
        for t in group:
            taxonomy = t.get("taxonomy")
            slug = t.get("slug")
            if taxonomy in ("category", "post_tag") and slug and slug != "uncategorized":
                tags.append(slug)
    seen: set[str] = set()
    out: list[str] = []
    for t in tags:
        if t not in seen:
            seen.add(t)
            out.append(t)
    return out


def excerpt_text(post: dict) -> str:
    raw = post.get("excerpt", {}).get("rendered", "")
    text = BeautifulSoup(raw, "lxml").get_text(" ", strip=True)
    text = decode_entities(text)
    if len(text) > 220:
        text = text[:217].rstrip() + "..."
    return text or decode_entities(post["title"]["rendered"])


def encode_url(url: str) -> str:
    parts = urllib.parse.urlsplit(url)
    path = urllib.parse.quote(urllib.parse.unquote(parts.path), safe="/:@!$&'()*+,;=-._~")
    query = urllib.parse.quote(urllib.parse.unquote(parts.query), safe="=&%")
    return urllib.parse.urlunsplit((parts.scheme, parts.netloc, path, query, parts.fragment))


def download_image(url: str, dest: Path, retries: int = 2) -> bool:
    if dest.exists() and dest.stat().st_size > 0:
        return True
    dest.parent.mkdir(parents=True, exist_ok=True)
    pending_images.append({"url": encode_url(url), "dest": str(dest.relative_to(ROOT))})
    if not DOWNLOAD:
        return False
    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(
                encode_url(url),
                headers={
                    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
                    "Accept": "image/*,*/*",
                    "Referer": SITE + "/",
                },
            )
            with urllib.request.urlopen(req, timeout=60) as resp:
                dest.write_bytes(resp.read())
            return True
        except Exception as e:
            last_err = e
            time.sleep(0.4 * (attempt + 1))
    print(f"  ! deferred image {url}: {last_err}")
    return False


def local_image_name(url: str, index: int) -> str:
    path = urllib.parse.urlparse(url).path
    name = Path(path).name
    name = urllib.parse.unquote(name)
    name = name.replace("\u202f", " ").replace("\xa0", " ")
    name = re.sub(r"[^\w.\-]+", "-", name)
    name = re.sub(r"-{2,}", "-", name).strip("-")
    if not name or name in (".", ".."):
        name = f"image-{index}.jpg"
    return name


def process_content(html_content: str, slug: str, featured_url: str | None = None) -> str:
    soup = BeautifulSoup(html_content, "lxml")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    for sel in [
        ".code-block-pro-copy-button",
        ".wp-block-kodex-blocks",
        "button",
        ".wpforms-container",
        ".dm-copy-text",
        ".dm-copy-confirmed",
        ".dm-error-message",
        ".dm-buttons",
        ".dm-copy",
        "[class*='dm-copy']",
        "[class*='dm-error']",
    ]:
        for el in soup.select(sel):
            el.decompose()

    # Normalize code blocks for cleaner markdown
    for pre in soup.find_all("pre"):
        code = pre.get_text("\n", strip=False)
        lang = ""
        code_el = pre.find("code")
        if code_el and code_el.get("class"):
            for cls in code_el.get("class"):
                if cls.startswith("language-"):
                    lang = cls.replace("language-", "")
        pre.replace_with(soup.new_string(f"\n```{lang}\n{code.rstrip()}\n```\n"))

    img_index = 0
    used_names: set[str] = set()

    for img in soup.find_all("img"):
        src = img.get("src") or img.get("data-src") or ""
        if not src:
            continue
        src = urllib.parse.urljoin(SITE, src)
        src = re.sub(r"-\d+x\d+(?=\.(?:jpe?g|png|gif|webp|avif)$)", "", src, flags=re.I)

        img_index += 1
        name = local_image_name(src, img_index)
        base, ext = Path(name).stem, Path(name).suffix
        candidate = name
        n = 1
        while candidate in used_names:
            candidate = f"{base}-{n}{ext}"
            n += 1
        used_names.add(candidate)

        dest = IMAGES_DIR / slug / candidate
        download_image(src, dest)
        local_path = f"/images/posts/{slug}/{candidate}"
        img["src"] = local_path
        img["alt"] = img.get("alt") or ""
        for attr in ("srcset", "data-src", "data-srcset", "sizes", "loading", "decoding", "class", "width", "height"):
            if img.has_attr(attr):
                del img[attr]

    body_html = str(soup.body) if soup.body else str(soup)
    body_html = re.sub(r"^<body[^>]*>|</body>$", "", body_html, flags=re.I)

    converter = html2text.HTML2Text()
    converter.body_width = 0
    converter.protect_links = True
    converter.wrap_list_items = False
    converter.ignore_emphasis = False
    converter.single_line_break = False
    converter.mark_code = False
    converter.bypass_tables = False
    markdown = converter.handle(body_html)

    markdown = decode_entities(markdown)
    # html2text protect_links wraps URLs as (<url>)
    markdown = re.sub(r"\]\(<([^>]+)>\)", r"](\1)", markdown)
    markdown = re.sub(r"<(https?://[^>\s]+)>", r"\1", markdown)
    # Prefer site-relative links for same-domain URLs
    markdown = markdown.replace("https://stuffbyyuki.com/", "/")
    markdown = re.sub(r"(?m)^[ \t]+[\*-] ", lambda m: m.group(0).lstrip()[0] + " ", markdown)
    markdown = re.sub(r"\n{3,}", "\n\n", markdown).strip() + "\n"
    markdown = re.sub(r"(?m)^(Copy|Copied|Use a different Browser)\s*$", "", markdown)
    markdown = re.sub(r"\n{3,}", "\n\n", markdown).strip() + "\n"
    return markdown


def yaml_escape(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"')


def write_post(post: dict) -> None:
    slug = post["slug"]
    title = decode_entities(post["title"]["rendered"])
    pub = post["date"][:10]
    modified = post.get("modified", "")[:10]
    category = category_for(post)
    tags = tags_for(post)
    description = excerpt_text(post)
    content_html = post["content"]["rendered"]

    print(f"→ {slug}")
    featured_url = None
    embedded = post.get("_embedded", {}).get("wp:featuredmedia", [])
    if embedded:
        featured_url = embedded[0].get("source_url")
    body = process_content(content_html, slug, featured_url=featured_url)

    hero = ""
    if featured_url:
        name = local_image_name(featured_url, 0)
        dest = IMAGES_DIR / slug / f"hero-{name}"
        download_image(featured_url, dest)
        hero = f"/images/posts/{slug}/hero-{name}"

    tags_yaml = "[" + ", ".join(f'"{t}"' for t in tags) + "]"
    fm = [
        "---",
        f'title: "{yaml_escape(title)}"',
        f'description: "{yaml_escape(description)}"',
        f"pubDate: {pub}",
    ]
    if modified and modified != pub:
        fm.append(f"updatedDate: {modified}")
    fm.append(f'category: "{category}"')
    fm.append(f"tags: {tags_yaml}")
    if hero:
        fm.append(f'heroImage: "{hero}"')
    fm.append("draft: false")
    fm.append("---")
    fm.append("")

    POSTS_DIR.mkdir(parents=True, exist_ok=True)
    (POSTS_DIR / f"{slug}.md").write_text("\n".join(fm) + body, encoding="utf-8")


def main() -> None:
    global DOWNLOAD
    parser = argparse.ArgumentParser()
    parser.add_argument("--from-json", type=Path, default=ROOT / "tmp" / "wp" / "all-posts-clean.json")
    parser.add_argument(
        "--offline",
        action="store_true",
        default=True,
        help="Skip live image downloads; write manifest only (default True)",
    )
    parser.add_argument("--download-images", action="store_true", help="Attempt live image downloads")
    args = parser.parse_args()
    DOWNLOAD = bool(args.download_images)
    if not args.from_json.exists():
        # fallback to older export filename
        alt = ROOT / "tmp" / "wp" / "all-posts.json"
        if alt.exists():
            args.from_json = alt

    if args.from_json.exists():
        print(f"Loading posts from {args.from_json}")
        posts = json.loads(args.from_json.read_text())
    else:
        print("Fetching posts from WordPress API...")
        posts = fetch_all_posts()

    print(f"Found {len(posts)} posts")
    # Remove old sample blog content if present
    blog_dir = ROOT / "src" / "content" / "blog"
    if blog_dir.exists():
        import shutil

        shutil.rmtree(blog_dir)

    for post in posts:
        write_post(post)

    # Deduplicate manifest
    uniq = {}
    for item in pending_images:
        uniq[item["dest"]] = item
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(json.dumps(list(uniq.values()), indent=2))
    print(f"Wrote {len(uniq)} image jobs to {MANIFEST}")
    print("Done.")


if __name__ == "__main__":
    main()
