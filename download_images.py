#!/usr/bin/env python3
"""Download WordPress-hosted images and rewrite URLs in Jekyll posts/pages."""

import os
import re
import sys
import time
import urllib.request
import urllib.error
from pathlib import Path
from urllib.parse import urlparse, urlunparse

REPO_DIR = Path(__file__).parent
POSTS_DIR = REPO_DIR / "_posts"
PAGES_DIR = REPO_DIR / "_pages"
ASSETS_DIR = REPO_DIR / "assets" / "images"

# Match http(s)://macmule.com/wp-content/uploads/... including optional query string
# Also handles a trailing > that html2text sometimes leaves
URL_RE = re.compile(
    r'(https?://(?:www\.)?macmule\.com/wp-content/uploads/[^\s"\')\]>]+?)(\?[^\s"\')\]>]*)?(?=>|\s|"|\'|\)|\]|$)'
)


def base_url(url):
    """Strip query string from a URL."""
    parsed = urlparse(url)
    return urlunparse(parsed._replace(query="", fragment=""))


def local_path_for(url):
    """Given a full upload URL, return the local asset path."""
    # e.g. .../wp-content/uploads/2024/01/image.png -> assets/images/2024/01/image.png
    parsed = urlparse(url)
    path = parsed.path  # /wp-content/uploads/2024/01/image.png
    # strip /wp-content/uploads prefix
    suffix = re.sub(r"^/wp-content/uploads/", "", path)
    return ASSETS_DIR / suffix


def jekyll_url_for(url):
    """Return the Jekyll-relative URL for a given upload URL."""
    parsed = urlparse(url)
    suffix = re.sub(r"^/wp-content/uploads/", "", parsed.path)
    return f"/assets/images/{suffix}"


def collect_urls(dirs):
    """Walk markdown files and collect all unique base upload URLs."""
    urls = set()
    for d in dirs:
        for md in d.glob("*.md"):
            text = md.read_text(encoding="utf-8")
            for m in URL_RE.finditer(text):
                urls.add(base_url(m.group(1)))
    return sorted(urls)


def download_all(urls):
    """Download each URL to its local path. Returns (ok, failed) lists."""
    ok = []
    failed = []
    total = len(urls)
    headers = {"User-Agent": "Mozilla/5.0 (compatible; jekyll-import/1.0)"}

    for i, url in enumerate(urls, 1):
        dest = local_path_for(url)
        if dest.exists():
            ok.append(url)
            print(f"  [{i}/{total}] skip (exists)  {dest.name}")
            continue

        dest.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                dest.write_bytes(resp.read())
            ok.append(url)
            print(f"  [{i}/{total}] ok            {dest.name}")
        except urllib.error.HTTPError as e:
            failed.append((url, str(e)))
            print(f"  [{i}/{total}] HTTP {e.code}       {url}")
        except Exception as e:
            failed.append((url, str(e)))
            print(f"  [{i}/{total}] ERROR          {url}  ({e})")

        # be polite — 50ms between requests
        time.sleep(0.05)

    return ok, failed


TEASER_RE = re.compile(r"(^\s*teaser:\s*)(https?://(?:www\.)?macmule\.com/wp-content/uploads/[^\s]+)", re.MULTILINE)


def rewrite_files(dirs):
    """Replace all upload URLs in markdown files with local Jekyll paths."""
    changed = 0
    for d in dirs:
        for md in d.glob("*.md"):
            original = md.read_text(encoding="utf-8")

            def replacer(m):
                clean = base_url(m.group(1))
                return jekyll_url_for(clean)

            updated = URL_RE.sub(replacer, original)

            # also rewrite teaser: URLs in front matter
            def teaser_replacer(m):
                clean = base_url(m.group(2))
                return m.group(1) + jekyll_url_for(clean)

            updated = TEASER_RE.sub(teaser_replacer, updated)

            if updated != original:
                md.write_text(updated, encoding="utf-8")
                changed += 1
    return changed


def write_failed_log(failed):
    log = REPO_DIR / "image_download_failures.txt"
    with log.open("w", encoding="utf-8") as f:
        for url, err in failed:
            f.write(f"{err}\t{url}\n")
    return log


def main():
    dirs = [POSTS_DIR, PAGES_DIR]

    print("Scanning markdown files for image URLs ...")
    urls = collect_urls(dirs)
    print(f"Found {len(urls)} unique images to download\n")

    print("Downloading ...")
    ok, failed = download_all(urls)

    print(f"\nRewriting URLs in markdown files ...")
    changed = rewrite_files(dirs)
    print(f"Updated {changed} files")

    print(f"\nSummary:")
    print(f"  Downloaded : {len(ok)}")
    print(f"  Failed     : {len(failed)}")
    print(f"  Files updated : {changed}")

    if failed:
        log = write_failed_log(failed)
        print(f"\nFailed URLs written to: {log}")
        print("These images will have broken links — check the log and re-run or fix manually.")


if __name__ == "__main__":
    main()
