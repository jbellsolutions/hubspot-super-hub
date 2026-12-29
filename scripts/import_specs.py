#!/usr/bin/env python3
"""Unpack ingested spec shards (from scripts/ingest_sources.py) into knowledge/upstream.

Keeps the versions the catalog uses (latest, beta, legacy), writes them as minified
JSON per domain/version, records provenance in knowledge/api-source.json, and rebuilds
knowledge/operations.json. Run on the text results only; it never fetches anything.

Usage: python3 scripts/import_specs.py INGEST_DIR
"""
import glob
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from hubspot_hub import catalog  # noqa: E402
from hubspot_hub.paths import DATA  # noqa: E402

def main(src):
    src = Path(src)
    index = json.loads((src / 'specs-index.json').read_text())
    keep = {(g, n, str(v['version'])): (d, t) for g, n, d, v, t in catalog.selected_versions(index)}
    up = DATA / 'upstream'; (up / 'specs').mkdir(parents=True, exist_ok=True)
    (up / 'specs-index.json').write_text(json.dumps(index, indent=1, ensure_ascii=False))
    written = []; skipped = 0; fetched = []
    for shard in sorted(glob.glob(str(src / 'specs-*.jsonl'))):
        for line in open(shard, encoding='utf-8'):
            r = json.loads(line)
            key = (r['group'], r['name'], str(r['version']))
            if key not in keep:
                skipped += 1; continue
            domain, track = keep[key]
            out = catalog.spec_file(domain, r['version']); out.parent.mkdir(parents=True, exist_ok=True)
            text = json.dumps(r['spec'], separators=(',', ':'), ensure_ascii=False)
            out.write_text(text)
            written.append(dict(domain=domain, group=r['group'], api=r['name'], version=str(r['version']), track=track, stage=r['stage'],
                                source=r['source'], fetched_at=r['fetched_at'], sha256_source=r['sha256'],
                                sha256_stored=hashlib.sha256(text.encode()).hexdigest()))
            fetched.append(r['fetched_at'])
    missing = sorted(f'{d}@{k[2]}' for k, (d, t) in keep.items() if not catalog.spec_file(d, k[2]).exists())
    source = dict(index='https://api.hubapi.com/public/api/spec/v1/specs', fetched_first=min(fetched) if fetched else None,
                  fetched_last=max(fetched) if fetched else None, imported_at=datetime.now(timezone.utc).isoformat(timespec='seconds'),
                  apis=len(index.get('results', [])), cataloged_versions=len(written), skipped_superseded=skipped, missing=missing,
                  note='Specs are HubSpot public API definitions published for developers. No license is asserted by this project.',
                  files=sorted(written, key=lambda w: (w['domain'], w['version'])))
    (DATA / 'api-source.json').write_text(json.dumps(source, indent=1))
    n = catalog.build()
    print(json.dumps(dict(cataloged_versions=len(written), skipped=skipped, missing=len(missing), operations=n)))

if __name__ == '__main__':
    main(sys.argv[1])
