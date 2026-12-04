#!/usr/bin/env python3
"""Keep Speaking's Part 2 photographs in the repo (4 Dec 2026, audit).

The 15 photos of Part 2 (skills/speaking/data/part2-turn.json) are loaded from
images.unsplash.com, which some school networks block; then a pupil gets a text
card instead of a photo (tools/photo-fallback.js). This script downloads each
photo once into assets/speaking/photos/ and points the JSON at the copy.

Run it from the repo's root on a computer with normal internet access:

    python3 tools/host-speaking-photos.py

then commit assets/speaking/photos/ and the JSON. It is safe to run again:
photos already downloaded are kept, and a photo that fails to download keeps
its Unsplash address. The Unsplash licence allows this use; each photo's
original address is kept beside it as "origin".
"""
import hashlib
import json
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / 'skills/speaking/data/part2-turn.json'
OUT = ROOT / 'assets/speaking/photos'
WEB = '/assets/speaking/photos/'


def photos(node):
    """Every dict with an Unsplash 'src', wherever it sits in the file."""
    if isinstance(node, dict):
        if isinstance(node.get('src'), str) and 'images.unsplash.com' in node['src']:
            yield node
        for v in node.values():
            yield from photos(v)
    elif isinstance(node, list):
        for v in node:
            yield from photos(v)


def main():
    data = json.loads(DATA.read_text(encoding='utf-8'))
    OUT.mkdir(parents=True, exist_ok=True)
    done = failed = 0
    for p in photos(data):
        url = p['src']
        # 1200 px wide is plenty for a phone and keeps each file small
        get = url.split('?')[0] + '?w=1200&q=70&fm=jpg&fit=crop'
        name = hashlib.sha1(url.split('?')[0].encode()).hexdigest()[:12] + '.jpg'
        dest = OUT / name
        if not dest.exists():
            try:
                req = urllib.request.Request(get, headers={'User-Agent': 'INTUITY photo copy'})
                with urllib.request.urlopen(req, timeout=30) as r:
                    dest.write_bytes(r.read())
            except Exception as e:  # keep the Unsplash address; the fallback card still covers it
                print('not downloaded:', url, '-', e)
                failed += 1
                continue
        p.setdefault('origin', url)
        p['src'] = WEB + name
        done += 1
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'{done} photo slots now point to {WEB}; {failed} kept their Unsplash address.')


if __name__ == '__main__':
    main()
