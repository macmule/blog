#!/usr/bin/env python3
"""Convert a WordPress WXR export to a Jekyll site."""

import os
import re
import sys
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path

import html2text

# --- config ---
REPO_DIR = Path(__file__).parent
POSTS_DIR = REPO_DIR / "_posts"
PAGES_DIR = REPO_DIR / "_pages"
XML_FILE = REPO_DIR / "macmule.WordPress.2026-12-07.xml"

WP_NS = "http://wordpress.org/export/1.2/"
CONTENT_NS = "http://purl.org/rss/1.0/modules/content/"
DC_NS = "http://purl.org/dc/elements/1.1/"
EXCERPT_NS = "http://wordpress.org/export/1.2/excerpt/"


def ns(tag, namespace):
    return f"{{{namespace}}}{tag}"


def get_text(element, tag, namespace=None):
    if namespace:
        child = element.find(ns(tag, namespace))
    else:
        child = element.find(tag)
    if child is None:
        return ""
    return (child.text or "").strip()


def slugify(text):
    text = text.lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-+", "-", text)
    return text.strip("-")


MORE_PLACEHOLDER = "JEKYLL_MORE_PLACEHOLDER_8675309"
MORE_BLOCK_RE = re.compile(r"<!--\s*wp:more\s*-->.*?<!--more-->.*?<!--\s*/wp:more\s*-->", re.DOTALL)
FIRST_IMG_RE = re.compile(r'<img[^>]+src=["\']([^"\']+)["\']', re.IGNORECASE)


def extract_first_image(html_content):
    m = FIRST_IMG_RE.search(html_content)
    return m.group(1) if m else None


def html_to_markdown(html_content):
    if not html_content:
        return ""
    # Preserve <!--more--> before html2text strips HTML comments
    html_content = MORE_BLOCK_RE.sub(MORE_PLACEHOLDER, html_content)
    h = html2text.HTML2Text()
    h.ignore_links = False
    h.ignore_images = False
    h.body_width = 0  # no line wrapping
    h.protect_links = True
    h.wrap_links = False
    result = h.handle(html_content).strip()
    return result.replace(MORE_PLACEHOLDER, "\n\n<!--more-->\n\n")


def escape_yaml_string(value):
    """Wrap value in double quotes, escaping internal double quotes."""
    value = value.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{value}"'


def build_front_matter(title, date_str, categories, tags, layout, teaser=""):
    lines = ["---"]
    lines.append(f"layout: {layout}")
    lines.append(f"title: {escape_yaml_string(title)}")
    lines.append(f"date: {date_str}")
    if teaser:
        lines.append("header:")
        lines.append(f"  teaser: {teaser}")
    if categories:
        lines.append("categories:")
        for cat in categories:
            lines.append(f"  - {escape_yaml_string(cat)}")
    if tags:
        lines.append("tags:")
        for tag in tags:
            lines.append(f"  - {escape_yaml_string(tag)}")
    lines.append("---")
    return "\n".join(lines)


def process_items(root):
    posts = []
    pages = []

    for item in root.iter("item"):
        post_type = get_text(item, "post_type", WP_NS)
        status = get_text(item, "status", WP_NS)

        if post_type not in ("post", "page"):
            continue
        if status not in ("publish", "private", "draft"):
            continue

        title = get_text(item, "title")
        date_raw = get_text(item, "post_date", WP_NS)
        slug = get_text(item, "post_name", WP_NS)
        content_html = get_text(item, "encoded", CONTENT_NS)
        excerpt_html = get_text(item, "encoded", EXCERPT_NS)

        # parse date
        try:
            dt = datetime.strptime(date_raw, "%Y-%m-%d %H:%M:%S")
            date_str = dt.strftime("%Y-%m-%d %H:%M:%S %z")
            file_date = dt.strftime("%Y-%m-%d")
        except ValueError:
            date_str = "2000-01-01 00:00:00 +0000"
            file_date = "2000-01-01"

        if not slug:
            slug = slugify(title) if title else "untitled"

        # categories and tags
        categories = []
        tags = []
        for cat_el in item.findall("category"):
            domain = cat_el.get("domain", "")
            nicename = cat_el.get("nicename", "")
            value = (cat_el.text or "").strip()
            if not value:
                value = nicename
            if domain == "category":
                categories.append(value)
            elif domain == "post_tag":
                tags.append(value)

        teaser_url = extract_first_image(content_html)
        content_md = html_to_markdown(content_html)

        layout = "single"
        front_matter = build_front_matter(
            title, date_str, categories, tags, layout, teaser=teaser_url or ""
        )

        body = f"{front_matter}\n\n{content_md}\n"

        entry = {
            "title": title,
            "date": file_date,
            "slug": slug,
            "body": body,
            "status": status,
        }

        if post_type == "page":
            pages.append(entry)
        else:
            posts.append(entry)

    return posts, pages


def write_posts(posts):
    POSTS_DIR.mkdir(exist_ok=True)
    written = 0
    skipped = 0
    for post in posts:
        filename = f"{post['date']}-{post['slug']}.md"
        # truncate very long filenames
        if len(filename) > 200:
            slug_trunc = post["slug"][:150]
            filename = f"{post['date']}-{slug_trunc}.md"
        filepath = POSTS_DIR / filename
        filepath.write_text(post["body"], encoding="utf-8")
        written += 1
    return written


def write_pages(pages):
    PAGES_DIR.mkdir(exist_ok=True)
    written = 0
    for page in pages:
        filename = f"{page['slug']}.md"
        filepath = PAGES_DIR / filename
        filepath.write_text(page["body"], encoding="utf-8")
        written += 1
    return written


def write_config(site_title, site_description, site_url):
    config = f"""title: {escape_yaml_string(site_title)}
description: {escape_yaml_string(site_description)}
url: "{site_url}"
baseurl: ""

# Build settings
theme: minima
permalink: /:title/

plugins:
  - jekyll-feed
  - jekyll-sitemap
  - jekyll-seo-tag

# Exclude files from build
exclude:
  - wp_to_jekyll.py
  - "*.xml"
  - vendor/
  - .bundle/
"""
    (REPO_DIR / "_config.yml").write_text(config, encoding="utf-8")


def write_gemfile():
    gemfile = """source "https://rubygems.org"

gem "jekyll", "~> 4.3"
gem "minima", "~> 2.5"

group :jekyll_plugins do
  gem "jekyll-feed", "~> 0.12"
  gem "jekyll-sitemap"
  gem "jekyll-seo-tag"
end
"""
    (REPO_DIR / "Gemfile").write_text(gemfile, encoding="utf-8")


def write_gitignore():
    content = """_site/
.sass-cache/
.jekyll-cache/
.jekyll-metadata
vendor/
.bundle/
Gemfile.lock
*.xml
"""
    (REPO_DIR / ".gitignore").write_text(content, encoding="utf-8")


def main():
    print(f"Parsing {XML_FILE} ...")
    tree = ET.parse(XML_FILE)
    root = tree.getroot()

    # extract site metadata
    channel = root.find("channel")
    site_title = get_text(channel, "title") if channel is not None else "macmule"
    site_description = get_text(channel, "description") if channel is not None else ""
    site_url = get_text(channel, "link") if channel is not None else "https://macmule.com"

    print(f"Site: {site_title} ({site_url})")

    posts, pages = process_items(root)
    print(f"Found {len(posts)} posts, {len(pages)} pages")

    n_posts = write_posts(posts)
    n_pages = write_pages(pages)

    print(f"\nDone!")
    print(f"  Posts written : {n_posts}  -> _posts/")
    print(f"  Pages written : {n_pages}  -> _pages/")


if __name__ == "__main__":
    main()
