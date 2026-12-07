import re
import os
import glob

posts_dir = '_posts'
files = glob.glob(os.path.join(posts_dir, '*.md'))

# Match a line that is ONLY a bare playlist URL (no markdown link syntax)
playlist_re = re.compile(
    r'^(https?://(?:www\.)?youtube\.com/playlist\?list=([\w-]+))\s*$'
)

total = 0
for path in sorted(files):
    with open(path) as f:
        lines = f.readlines()

    new_lines = []
    changed = []
    for line in lines:
        m = playlist_re.match(line)
        if m:
            list_id = m.group(2)
            new_line = '{{% include youtube.html id="videoseries?list={}" %}}\n'.format(list_id)
            changed.append((line.strip(), new_line.strip()))
            new_lines.append(new_line)
        else:
            new_lines.append(line)

    if changed:
        with open(path, 'w') as f:
            f.writelines(new_lines)
        print(f'\n{os.path.basename(path)}:')
        for old, new in changed:
            print(f'  - {old}')
            print(f'  + {new}')
        total += len(changed)

print(f'\nTotal: {total} playlist URL(s) converted.')
