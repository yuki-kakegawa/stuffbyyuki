#!/usr/bin/env python3
"""Download missing post images from live WordPress, then backfill heroImage."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
POSTS_DIR = ROOT / "src" / "content" / "posts"
IMAGES_DIR = ROOT / "public" / "images" / "posts"
JSON_PATH = ROOT / "tmp" / "wp" / "all-posts-clean.json"
SITE = "https://stuffbyyuki.com"


def log(msg: str) -> None:
    print(msg, flush=True)


def local_image_name(url: str, index: int) -> str:
    from urllib.parse import unquote, urlparse

    path = urlparse(url).path
    name = Path(unquote(path)).name
    name = name.replace("\u202f", " ").replace("\xa0", " ")
    name = re.sub(r"[^\w.\-]+", "-", name)
    name = re.sub(r"-{2,}", "-", name).strip("-")
    if not name or name in (".", ".."):
        name = f"image-{index}.jpg"
    return name


def strip_size_suffix(url: str) -> str:
    url = url.split("?")[0]
    return re.sub(r"-\d+x\d+(?=\.(?:jpe?g|png|gif|webp|avif)$)", "", url, flags=re.I)


def collect_urls(html: str) -> list[str]:
    from urllib.parse import urljoin

    soup = BeautifulSoup(html, "lxml")
    urls: list[str] = []
    for img in soup.find_all("img"):
        src = img.get("src") or img.get("data-src") or ""
        if not src:
            continue
        src = strip_size_suffix(urljoin(SITE, src))
        urls.append(src)
    return urls


def download_curl(url: str, dest: Path) -> bool:
    if dest.exists() and dest.stat().st_size > 0:
        return True
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    cmd = [
        "curl",
        "-fsSL",
        "--http1.1",
        "--retry",
        "3",
        "--retry-delay",
        "1",
        "--connect-timeout",
        "15",
        "--max-time",
        "60",
        "-A",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
        "-e",
        SITE + "/",
        "-o",
        str(tmp),
        url,
    ]
    try:
        subprocess.run(cmd, check=True, capture_output=True)
        if tmp.exists() and tmp.stat().st_size > 0:
            tmp.replace(dest)
            return True
    except subprocess.CalledProcessError as e:
        err = (e.stderr or b"").decode("utf-8", "replace")[:200]
        log(f"  ! fail {url} -> {dest.name}: {err}")
    if tmp.exists():
        tmp.unlink(missing_ok=True)
    return False


def update_hero_if_missing(slug: str, hero_rel: str) -> None:
    path = POSTS_DIR / f"{slug}.md"
    if not path.exists():
        return
    text = path.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if len(parts) < 3:
        return
    fm, body = parts[1], parts[2]
    if re.search(r"(?m)^heroImage:", fm):
        return
    if not (ROOT / "public" / hero_rel.lstrip("/")).exists():
        return
    fm = re.sub(r"(?m)^(draft:)", f'heroImage: "{hero_rel}"\n\\1', fm, count=1)
    path.write_text(f"---{fm}---{body}", encoding="utf-8")
    log(f"  + heroImage for {slug}")


def backfill_heroes_from_disk() -> None:
    """For posts with local images but no heroImage, set the first image as hero."""
    for md in sorted(POSTS_DIR.glob("*.md")):
        text = md.read_text(encoding="utf-8")
        parts = text.split("---", 2)
        if len(parts) < 3:
            continue
        fm, body = parts[1], parts[2]
        if re.search(r"(?m)^heroImage:", fm):
            continue
        slug = md.stem
        folder = IMAGES_DIR / slug
        if not folder.exists():
            continue
        files = sorted(
            [p for p in folder.iterdir() if p.is_file() and p.stat().st_size > 0],
            key=lambda p: (0 if p.name.startswith("hero-") else 1, p.name),
        )
        if not files:
            # try body-referenced path
            m = re.search(r"/images/posts/" + re.escape(slug) + r"/([^)\s\"']+)", body)
            if m and (folder / m.group(1)).exists():
                files = [folder / m.group(1)]
        if not files:
            continue
        pick = files[0]
        rel = f"/images/posts/{slug}/{pick.name}"
        fm = re.sub(r"(?m)^(draft:)", f'heroImage: "{rel}"\n\\1', fm, count=1)
        md.write_text(f"---{fm}---{body}", encoding="utf-8")
        log(f"  + heroImage (disk) for {slug}")


def main() -> None:
    if not JSON_PATH.exists():
        log(f"Missing {JSON_PATH}")
        sys.exit(1)

    posts = json.loads(JSON_PATH.read_text())
    ok = 0
    fail = 0
    skipped = 0

    for post in posts:
        slug = post["slug"]
        urls = collect_urls(post["content"]["rendered"])
        featured = None
        embedded = post.get("_embedded", {}).get("wp:featuredmedia", [])
        if embedded:
            featured = embedded[0].get("source_url")
            if featured:
                featured = strip_size_suffix(featured)
                urls = [featured] + urls

        seen: set[str] = set()
        uniq: list[str] = []
        for u in urls:
            if u not in seen:
                seen.add(u)
                uniq.append(u)

        if not uniq:
            log(f"· {slug} (no images)")
            continue

        log(f"→ {slug} ({len(uniq)} images)")
        first_local: str | None = None
        for i, url in enumerate(uniq, start=1):
            name = local_image_name(url, i)
            if featured and url == featured:
                dest = IMAGES_DIR / slug / f"hero-{name}"
                local_rel = f"/images/posts/{slug}/hero-{name}"
            else:
                dest = IMAGES_DIR / slug / name
                local_rel = f"/images/posts/{slug}/{name}"

            if dest.exists() and dest.stat().st_size > 0:
                skipped += 1
                if first_local is None:
                    first_local = local_rel
                # ensure body filename exists alongside hero-
                if dest.name.startswith("hero-"):
                    body_dest = IMAGES_DIR / slug / name
                    if not body_dest.exists():
                        body_dest.write_bytes(dest.read_bytes())
                continue

            if download_curl(url, dest):
                ok += 1
                if first_local is None:
                    first_local = local_rel
                if dest.name.startswith("hero-"):
                    body_dest = IMAGES_DIR / slug / name
                    if not body_dest.exists():
                        body_dest.write_bytes(dest.read_bytes())
                log(f"  ✓ {dest.name}")
            else:
                fail += 1

        if first_local:
            update_hero_if_missing(slug, first_local)

    log("Backfilling heroes from disk…")
    backfill_heroes_from_disk()
    log(f"Done. new={ok} skipped={skipped} failed={fail}")


if __name__ == "__main__":
    main()
