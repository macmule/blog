import os
import re

POSTS_DIR = "/Users/ben.toms/Git/macmule/blog/_posts"

# Match bare YouTube watch URLs (whole line)
WATCH_RE = re.compile(
    r'^https?://(?:www\.)?youtube\.com/watch\?(?:[^&\s]*&)*v=([A-Za-z0-9_-]+)[^\s]*$'
)
# Match bare youtu.be short URLs (whole line)
SHORT_RE = re.compile(
    r'^https?://youtu\.be/([A-Za-z0-9_-]+)(?:[?#][^\s]*)?$'
)

def extract_id(line):
    stripped = line.strip()
    m = WATCH_RE.match(stripped)
    if m:
        return m.group(1)
    m = SHORT_RE.match(stripped)
    if m:
        return m.group(1)
    return None

total_replacements = 0

for fname in sorted(os.listdir(POSTS_DIR)):
    if not fname.endswith('.md'):
        continue
    fpath = os.path.join(POSTS_DIR, fname)
    with open(fpath, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    new_lines = []
    changes = []
    for i, line in enumerate(lines, 1):
        vid_id = extract_id(line)
        if vid_id:
            new_line = '{{% include youtube.html id="{}" %}}\n'.format(vid_id)
            changes.append((i, line.strip(), new_line.strip()))
            new_lines.append(new_line)
        else:
            new_lines.append(line)

    if changes:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.writelines(new_lines)
        print(f"\n{fname} ({len(changes)} replacement{'s' if len(changes)>1 else ''}):")
        for lineno, old, new in changes:
            print(f"  line {lineno}: {old}")
            print(f"          → {new}")
        total_replacements += len(changes)

print(f"\nDone. {total_replacements} total replacement{'s' if total_replacements != 1 else ''}.")
