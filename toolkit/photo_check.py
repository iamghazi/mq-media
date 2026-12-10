# Check a carousel's photos against photos/USED.md (no photo may go out twice).
# usage: python3 toolkit/photo_check.py carousels/<date>/<name>/slides.json [--allow <this post folder>]
# Prints "USED <id> ..." for each photo already logged for another post, "NEW <id>" otherwise. Exit 1 if any is USED.
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = re.compile(r'(gbp-\d{3}|unsplash-[a-z0-9-]+?|pexels-[a-z0-9-]+?)(?:-crop)?\.(?:jpe?g|png)$')

def photo_id(path):
    m = ID.search(os.path.basename(path))
    return m.group(1) if m else None

def used():
    rows = {}
    for line in open(os.path.join(ROOT, 'photos', 'USED.md'), encoding='utf-8'):
        if line.startswith('| ') and not line.startswith('| Photo ID') and not line.startswith('|---'):
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            rows.setdefault(cells[0], []).append(cells)
    return rows

def main():
    sj = sys.argv[1]
    folder = os.path.relpath(os.path.dirname(os.path.abspath(sj)), ROOT)
    U = used(); bad = 0
    for i, sl in enumerate(json.load(open(sj))['slides'], 1):
        img = sl.get('img')
        if not img: continue
        pid = photo_id(img)
        if not pid:
            print(f'UNKNOWN slide {i}: {img} (name the file after its source, e.g. bg-08-gbp-025.jpg)'); bad = 1; continue
        other = [r for r in U.get(pid, []) if folder not in r[2]]
        if other:
            print(f'USED slide {i}: {pid} -> {other[0][1]}, {other[0][2]}'); bad = 1
        else:
            print(f'NEW  slide {i}: {pid}')
    sys.exit(bad)

if __name__ == '__main__':
    main()
