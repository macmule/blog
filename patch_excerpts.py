#!/usr/bin/env python3
"""Patch Jekyll posts: add <!--more--> after first paragraph and set header teaser image."""

import re
from pathlib import Path

POSTS_DIR = Path(__file__).parent / "_posts"

FRONT_MATTER_RE = re.compile(r"^---\n.*?\n---\n", re.DOTALL)
IMAGE_RE = re.compile(r"!\[[^\]]*\]\((/assets/images/[^)]+)\)")


def first_image(body):
    m = IMAGE_RE.search(body)
    return m.group(1) if m else None


def insert_more(body):
    """Insert <!--more--> after the first non-empty paragraph (blank-line delimited)."""
    paragraphs = re.split(r"\n\n+", body.strip())
    if not paragraphs:
        return body
    result = paragraphs[0] + "\n\n<!--more-->\n\n" + "\n\n".join(paragraphs[1:])
    return result


def add_teaser_to_front_matter(front_matter, image_path):
    """Add header teaser to front matter YAML block."""
    if "header:" in front_matter:
        return front_matter
    # Insert before closing ---
    return front_matter.rstrip("---\n") + f"header:\n  teaser: {image_path}\n---\n"


def patch_file(md_path):
    text = md_path.read_text(encoding="utf-8")

    fm_match = FRONT_MATTER_RE.match(text)
    if not fm_match:
        return False

    front_matter = fm_match.group(0)
    body = text[fm_match.end():]

    # skip if already patched
    if "<!--more-->" in body:
        return False

    changed = False

    # add teaser from first image
    img = first_image(body)
    if img and "header:" not in front_matter:
        front_matter = add_teaser_to_front_matter(front_matter, img)
        changed = True

    # insert <!--more--> after first paragraph
    new_body = insert_more(body)
    if new_body != body:
        changed = True

    if changed:
        md_path.write_text(front_matter + new_body, encoding="utf-8")

    return changed


def main():
    patched = 0
    for md in sorted(POSTS_DIR.glob("*.md")):
        if patch_file(md):
            patched += 1
    print(f"Patched {patched} posts")


if __name__ == "__main__":
    main()
