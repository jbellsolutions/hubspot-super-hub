#!/usr/bin/env python3
"""Write knowledge/doc-links.jsonl: id, kind, url, title and small metadata for every archived HubSpot page.

The public copy ships this index instead of HubSpot's text, so search still finds the right page and
`hshub docs read ID --live` fetches it from HubSpot when needed. Run where the archive exists (the
owner's private copy); without an archive the existing file is kept.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from hubspot_hub import knowledge  # noqa: E402

KEEP = {'devdoc': ('section', 'version', 'description'), 'kb': ('category', 'required', 'last_updated'), 'changelog': ('announced',)}

def main():
    rows = []
    for rid, kind, url, title, meta, _text in knowledge._archive_records():
        m = {k: meta.get(k) for k in KEEP[kind] if meta.get(k)}
        if m.get('description'):
            m['description'] = ' '.join(m['description'].split())[:240]
        rows.append(dict(id=rid, kind=kind, url=url, title=title, meta=m))
    if not rows:
        print('No archive here; keeping the existing ' + knowledge.LINKS); return 0
    rows.sort(key=lambda r: r['id'])
    target = knowledge.DATA / knowledge.LINKS
    target.write_text(''.join(json.dumps(r, ensure_ascii=False, sort_keys=True) + '\n' for r in rows), encoding='utf-8')
    counts = {k: sum(1 for r in rows if r['kind'] == k) for k in KEEP}
    print(json.dumps(dict(written=str(target), total=len(rows), **counts)))
    return 0

if __name__ == '__main__':
    sys.exit(main())
