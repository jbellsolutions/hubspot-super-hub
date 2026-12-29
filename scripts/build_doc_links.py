#!/usr/bin/env python3
"""Write knowledge/doc-links.jsonl: id, kind, url, title and small metadata for every archived HubSpot page.

The public copy ships this index instead of HubSpot's text, so search still finds the right page and
`hshub docs read ID --live` fetches it from HubSpot when needed. Run where the archive exists (the
owner's private copy); without an archive the existing file is kept.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from hubspot_hub import knowledge  # noqa: E402

KEEP = {'devdoc': ('section', 'version', 'description'), 'kb': ('category', 'required', 'last_updated'), 'changelog': ('announced',)}

URL = re.compile(r'https?://(?:knowledge|developers)\.hubspot\.com/[A-Za-z0-9/_.%-]+')
WORDS = {'sms': 'SMS', 'crm': 'CRM', 'api': 'API', 'apis': 'APIs', 'ai': 'AI', 'mcp': 'MCP', 'url': 'URL', 'urls': 'URLs', 'csv': 'CSV',
         'a2p': 'A2P', 'gdpr': 'GDPR', 'ip': 'IP', 'ssl': 'SSL', 'dns': 'DNS', 'seo': 'SEO', 'cms': 'CMS', 'faq': 'FAQ', 'id': 'ID',
         'ids': 'IDs', 'utm': 'UTM', 'pdf': 'PDF', 'sso': 'SSO', 'cta': 'CTA', 'ctas': 'CTAs', 'abm': 'ABM', 'spf': 'SPF', 'dkim': 'DKIM',
         'dmarc': 'DMARC', 'hubdb': 'HubDB', 'oauth': 'OAuth', 'whatsapp': 'WhatsApp', 'hubspot': 'HubSpot', 'linkedin': 'LinkedIn',
         'chatgpt': 'ChatGPT', 'youtube': 'YouTube', 'claude': 'Claude', 'gemini': 'Gemini', 'copilot': 'Copilot', 'stripe': 'Stripe'}

def title_from_link(url):
    words = url.rstrip('/').rsplit('/', 1)[-1].replace('_', '-').split('-')
    text = ' '.join(WORDS.get(w.lower(), w) for w in words if w)
    return text[:1].upper() + text[1:]

def cited_pages(known_urls, known_ids):
    """HubSpot pages our own playbooks, skills and docs link to but the archive lacks: listed as title-from-link entries."""
    found = {}
    files = [f for pattern in ('knowledge/playbooks/**/*.md', 'skills/**/*.md', 'docs/*.md', '*.md') for f in ROOT.glob(pattern)]
    files.append(ROOT / 'hubspot_hub' / 'data' / 'dashboard_pages.json')
    for f in files:
        if not f.is_file() or 'clients' in f.parts:
            continue
        for raw in URL.findall(f.read_text(encoding='utf-8', errors='ignore')):
            target = knowledge._live_target(raw.rstrip('.'))
            if not target or target[0] in known_urls:
                continue
            url, kind = target
            rid = ('kb:' if kind == 'kb' else 'dev:') + url.split('.hubspot.com/', 1)[1].removeprefix('docs/')
            if rid not in known_ids:
                found[rid] = dict(id=rid, kind=kind, url=url, title=title_from_link(url), meta=dict(title_from_link=True))
    return list(found.values())

def main():
    rows = []
    for rid, kind, url, title, meta, _text in knowledge._archive_records():
        m = {k: meta.get(k) for k in KEEP[kind] if meta.get(k)}
        if m.get('description'):
            m['description'] = ' '.join(m['description'].split())[:240]
        rows.append(dict(id=rid, kind=kind, url=url, title=title, meta=m))
    if not rows:
        print('No archive here; keeping the existing ' + knowledge.LINKS); return 0
    cited = cited_pages({r['url'].removesuffix('.md').rstrip('/') for r in rows}, {r['id'] for r in rows})
    rows += cited
    rows.sort(key=lambda r: r['id'])
    target = knowledge.DATA / knowledge.LINKS
    target.write_text(''.join(json.dumps(r, ensure_ascii=False, sort_keys=True) + '\n' for r in rows), encoding='utf-8')
    counts = {k: sum(1 for r in rows if r['kind'] == k) for k in KEEP}
    print(json.dumps(dict(written=str(target), total=len(rows), cited_not_archived=len(cited), **counts)))
    return 0

if __name__ == '__main__':
    sys.exit(main())
