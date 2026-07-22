#!/usr/bin/env python3
"""Clean migrated Markdown posts: dedupe hero images and strip common WP artifacts."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "src" / "content" / "posts"


def basename_key(path: str) -> str:
    name = Path(path.split("?")[0]).name
    name = re.sub(r"^hero-", "", name, flags=re.I)
    name = re.sub(r"-\d+x\d+(?=\.(?:jpe?g|png|gif|webp|avif)$)", "", name, flags=re.I)
    name = re.sub(r"-scaled(?=\.(?:jpe?g|png|gif|webp|avif)$)", "", name, flags=re.I)
    return Path(name).stem.lower()


def images_match(a: str, b: str) -> bool:
    ka, kb = basename_key(a), basename_key(b)
    if not ka or not kb:
        return False
    return ka == kb or ka.startswith(kb) or kb.startswith(ka) or ka in kb or kb in ka


CAPTION_HINT = re.compile(
    r"(?i)^(image\s+(source|credit|by|from|generated)|credit\s*:|_?image\b)",
)


def strip_leading_hero(body: str, hero: str | None) -> tuple[str, str | None]:
    """Preserve post body structure; do not strip opening images."""
    return body, hero


def clean_body(body: str) -> str:
    # html2text autolink wrappers
    body = re.sub(r"<(https?://[^>\s]+)>", r"\1", body)
    # sticky italic caption glued to image: ![](url)_caption_
    body = re.sub(
        r"(!\[[^\]]*\]\([^)]+\))_([^_\n]+)_",
        r"\1\n\n_\2_",
        body,
    )
    # credit glued to image on same line
    body = re.sub(
        r"(!\[[^\]]*\]\([^)]+\))[ \t]*(credit:[^\n]+)",
        r"\1\n\n\2",
        body,
        flags=re.I,
    )
    # normalize list markers
    body = re.sub(r"(?m)^[ \t]+\* ", "* ", body)
    body = re.sub(r"(?m)^[ \t]+- ", "- ", body)
    # leftover empty angle brackets
    body = body.replace("<>", "")
    # collapse excess blank lines
    body = re.sub(r"\n{3,}", "\n\n", body).strip() + "\n"
    return body


def process_file(path: Path) -> bool:
    raw = path.read_text(encoding="utf-8")
    if not raw.startswith("---"):
        return False
    parts = raw.split("---", 2)
    if len(parts) < 3:
        return False
    fm = parts[1]
    body = parts[2]

    hero_m = re.search(r'^heroImage:\s*"([^"]+)"\s*$', fm, re.M)
    hero = hero_m.group(1) if hero_m else None
    new_body, new_hero = strip_leading_hero(body, hero)
    new_body = clean_body(new_body)

    new_fm = fm
    if new_hero and not hero:
        # insert hero before draft line
        if re.search(r"(?m)^draft:", new_fm):
            new_fm = re.sub(
                r"(?m)^(draft:)",
                f'heroImage: "{new_hero}"\n\\1',
                new_fm,
                count=1,
            )
        else:
            new_fm = new_fm.rstrip() + f'\nheroImage: "{new_hero}"\n'

    new_raw = f"---{new_fm}---\n{new_body}"
    if new_raw != raw:
        path.write_text(new_raw, encoding="utf-8")
        return True
    return False


def main() -> None:
    changed = 0
    for path in sorted(POSTS.glob("*.md")):
        if process_file(path):
            changed += 1
            print(f"cleaned {path.name}")
    print(f"Updated {changed} posts")


if __name__ == "__main__":
    main()
