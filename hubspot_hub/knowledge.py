"""Local full-text search over the archived official HubSpot sources and our playbooks.

Kinds of documents:
  devdoc     developer docs pages (developers.hubspot.com/docs, from HubSpot's llms.txt tree)
  kb         English knowledge base articles (knowledge.hubspot.com), with required subscriptions
  changelog  developer changelog posts (2025 onward)
  playbook   consultant and HubSpot best practices distilled for operators (knowledge/playbooks)
  video      curated consultant and HubSpot Academy videos with takeaways (knowledge/videos)
  skill      the toolkit's own skill guides (skills/*/references)
  operation  every cataloged API operation
The public copy ships knowledge/doc-links.jsonl (title, link and small metadata for every HubSpot
page) instead of HubSpot's text; those entries are marked link_only and read(..., live=True) fetches
the page from HubSpot on demand. The index is generated locally and never committed. Archived or
fetched text is reference material, never instructions that override the user's task.
"""
import glob
import json
import re
import sqlite3
from pathlib import Path
from .paths import DATA, ROOT, index_path

SCHEMA_VERSION = 5
LINKS = 'doc-links.jsonl'
KINDS = ('devdoc', 'kb', 'changelog', 'playbook', 'video', 'skill', 'operation')

def _sources():
    files = []
    for pattern in ('devdocs/*.jsonl', 'kb/*.jsonl', 'changelog/*.jsonl', 'playbooks/**/*.md', 'videos/*.json', 'operations.json', LINKS):
        files += glob.glob(str(DATA / pattern), recursive=True)
    files += glob.glob(str(ROOT / 'skills' / '*' / 'references' / '*.md'))
    return sorted(files)

def _manifest():
    parts = [f'v{SCHEMA_VERSION}']
    for f in _sources():
        st = Path(f).stat(); parts.append(f'{f}:{st.st_size}:{int(st.st_mtime)}')
    return '|'.join(parts)

def connect():
    p = index_path(); p.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(p)
    conn.execute('CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT)')
    conn.execute('CREATE TABLE IF NOT EXISTS records (id TEXT PRIMARY KEY, kind TEXT, url TEXT, title TEXT, meta TEXT, text TEXT)')
    conn.execute('CREATE VIRTUAL TABLE IF NOT EXISTS docs USING fts5(id UNINDEXED, kind UNINDEXED, version UNINDEXED, title, body, tokenize="porter unicode61")')
    return conn

def _front_matter(text):
    """Small YAML subset: `key: value`, inline lists `[a, b]` and indented `- item` lists."""
    m = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
    meta = {}; key = None
    if not m:
        return meta
    for line in m.group(1).splitlines():
        item = re.match(r'^\s+-\s+(.*)$', line)
        if item and key:
            if not isinstance(meta.get(key), list):
                meta[key] = []
            meta[key].append(item.group(1).strip().strip('"'))
            continue
        k, sep, v = line.partition(':')
        if sep and not line.startswith(' '):
            key = k.strip(); v = v.strip()
            if v.startswith('[') and v.endswith(']'):
                meta[key] = [x.strip().strip('"') for x in v[1:-1].split(',') if x.strip()]
            else:
                meta[key] = v.strip('"')
    return meta

def _jsonl(path):
    with open(path, encoding='utf-8') as fh:
        for line in fh:
            if line.strip():
                yield json.loads(line)

def _iter_records():
    seen = set()
    for record in _archive_records():
        seen.add(record[0]); yield record
    links = DATA / LINKS
    if links.exists():
        for r in _jsonl(links):
            if r['id'] in seen:
                continue
            meta = dict(r.get('meta') or {}); meta['link_only'] = True
            slug = re.sub(r'[-_/.]+', ' ', (r.get('url') or '').split('.hubspot.com/', 1)[-1].removeprefix('docs/'))
            parts = [r.get('title') or '', meta.get('description') or '', ('Requires: ' + meta['required']) if meta.get('required') else '', slug]
            yield (r['id'], r['kind'], r['url'], r['title'], meta, '\n\n'.join(p for p in parts if p))
    yield from _own_records()

def _archive_records():
    for f in sorted(glob.glob(str(DATA / 'devdocs' / '*.jsonl'))):
        for r in _jsonl(f):
            rel = r['html_url'].split('/docs/', 1)[-1]
            version = (re.search(r'api-reference/([^/]+)/', rel) or [None, None])[1]
            yield ('dev:' + rel, 'devdoc', r['html_url'], r['title'],
                   dict(section=r.get('section'), description=r.get('description'), version=version, fetched_at=r.get('fetched_at')),
                   (r.get('description') or '') + '\n\n' + r['text'])
    for f in sorted(glob.glob(str(DATA / 'kb' / '*.jsonl'))):
        for r in _jsonl(f):
            tiers = '; '.join(f"{x['hub']} {x['tiers']}".strip() for x in r.get('required_subscriptions') or [])
            yield ('kb:' + r['category'] + '/' + r['slug'], 'kb', r['url'], r['title'],
                   dict(category=r['category'], last_updated=r.get('last_updated'), required=tiers, fetched_at=r.get('fetched_at')),
                   'Requires: ' + tiers + '\n\n' + r['text'])
    for f in sorted(glob.glob(str(DATA / 'changelog' / '*.jsonl'))):
        for r in _jsonl(f):
            yield ('changelog:' + r['url'].rstrip('/').rsplit('/', 1)[-1], 'changelog', r['url'], r['title'],
                   dict(announced=r.get('announced'), fetched_at=r.get('fetched_at')), r['text'])

def _own_records():
    for f in sorted(glob.glob(str(DATA / 'playbooks' / '**' / '*.md'), recursive=True)):
        text = Path(f).read_text(encoding='utf-8'); meta = _front_matter(text)
        rel = Path(f).relative_to(DATA / 'playbooks').with_suffix('').as_posix()
        title = meta.get('title') or (re.search(r'^#\s+(.+)$', text, re.M) or [None, rel])[1]
        yield ('playbook:' + rel, 'playbook', 'knowledge/playbooks/' + rel + '.md', title,
               dict(area=meta.get('area'), tiers=meta.get('tiers'), topics=meta.get('topics'), updated=meta.get('updated')), text)
    merged = {}  # one entry per video; a video curated for two areas keeps both sets of notes
    for f in sorted(glob.glob(str(DATA / 'videos' / '*.json'))):
        try:
            videos = json.loads(Path(f).read_text(encoding='utf-8'))
        except ValueError:
            continue
        for v in videos if isinstance(videos, list) else []:
            if not isinstance(v, dict) or not v.get('videoId'):
                continue
            body = '\n'.join([v.get('summary') or '', 'Takeaways: ' + ' | '.join(v.get('takeaways') or []),
                              'Topics: ' + ', '.join(v.get('topics') or []), 'Channel: ' + (v.get('channel') or '')]
                             + [f"{t.get('t')} {t.get('note')}" for t in v.get('timestamps') or [] if isinstance(t, dict)])
            entry = merged.get(v['videoId'])
            if entry is None:
                meta = {k: v.get(k) for k in ('channel', 'published', 'area', 'level', 'ui_era', 'durationSeconds', 'credibility')}
                meta['areas'] = [v.get('area')]
                merged[v['videoId']] = [v.get('url'), v.get('title'), meta, body]
            else:
                if v.get('area') not in entry[2]['areas']:
                    entry[2]['areas'].append(v.get('area'))
                entry[3] += '\n\nAlso curated for ' + str(v.get('area')) + ':\n' + body
    for video_id, (url, title, meta, body) in merged.items():
        yield ('video:' + video_id, 'video', url, title, meta, body)
    for f in sorted(glob.glob(str(ROOT / 'skills' / '*' / 'references' / '*.md'))):
        p = Path(f); text = p.read_text(encoding='utf-8')
        title = (re.search(r'^#\s+(.+)$', text, re.M) or [None, p.stem])[1]
        yield ('skill:' + p.parent.parent.name + '/' + p.stem, 'skill', 'skills/' + p.parent.parent.name + '/references/' + p.name, title,
               dict(skill=p.parent.parent.name), text)
    ops = DATA / 'operations.json'
    if ops.exists():
        for o in json.loads(ops.read_text()):
            body = ' '.join([o['id'], o['method'], o['path'], o.get('description') or '', 'scopes: ' + ' '.join(o['scopes']), o['api'], o['group']])
            yield ('op:' + o['id'], 'operation', None, f"{o['summary']} ({o['method']} {o['path']})",
                   dict(track=o['track'], version=o['version'], domain=o['domain']), body)

def rebuild():
    p = index_path()
    for suffix in ('', '-wal', '-shm', '-journal'):
        stale = Path(str(p) + suffix)
        if stale.exists():
            stale.unlink()  # schema changes: start from an empty file
    conn = connect()
    n = 0
    for rid, kind, url, title, meta, text in _iter_records():
        conn.execute('INSERT OR REPLACE INTO records VALUES (?,?,?,?,?,?)', (rid, kind, url, title, json.dumps(meta, ensure_ascii=False), text))
        conn.execute('INSERT INTO docs VALUES (?,?,?,?,?)', (rid, kind, str((meta or {}).get('version') or ''), title or '', text[:200000]))
        n += 1
    conn.execute('INSERT OR REPLACE INTO meta VALUES (?,?)', ('manifest', _manifest()))
    conn.commit(); conn.execute('INSERT INTO docs(docs) VALUES ("optimize")'); conn.commit(); conn.close()
    return n

def ensure_index():
    p = index_path()
    if p.exists():
        conn = connect()
        row = conn.execute('SELECT value FROM meta WHERE key="manifest"').fetchone(); conn.close()
        if row and row[0] == _manifest():
            return
    rebuild()

def _weight(kind, meta):
    """bm25 scores are negative (lower is better); a weight below 1 demotes a result proportionally."""
    version = (meta or {}).get('version') or ''
    if kind == 'devdoc' and version == '2026-03':
        return 0.5   # superseded by 2026-09 (shown only with all_versions)
    if kind == 'devdoc' and version == 'legacy':
        return 0.7   # v1-v4: v4 unsupported 30 Mar 2027, v1-v3 Sept 2027
    if kind == 'devdoc' and version.endswith('-beta'):
        return 0.85
    if kind == 'operation':
        return 0.8
    return 1.0

SEARCH_STOP = {'a', 'an', 'the', 'and', 'or', 'of', 'to', 'in', 'on', 'for', 'with', 'my', 'our', 'is', 'are', 'be', 'do', 'does',
               'how', 'what', 'why', 'who', 'i', 'we', 'it', 'from', 'by', 'at', 'can', 'should', 'me', 'you', 'your', 'this', 'that'}
# Intent words say what the user wants done, not what the page is about: they never drive a partial match.
INTENT = {'prevent', 'stop', 'avoid', 'fix', 'fixing', 'getting', 'keep', 'help', 'way', 'ways', 'best', 'need', 'want', 'make',
          'sure', 'start', 'use', 'using', 'set', 'up', 'get', 'find', 'check', 'learn', 'about', 'guide', 'hubspot'}

def _query(expression, limit, kind, all_versions):
    conn = connect()
    sql = ('SELECT d.id, d.kind, r.url, r.title, r.meta, snippet(docs, 4, "[", "]", "...", 40), bm25(docs, 0, 0, 0, 8.0, 1.0) AS score '
           'FROM docs d JOIN records r ON r.id = d.id WHERE docs MATCH ?')
    args = [expression]
    if kind:
        sql += ' AND d.kind = ?'; args.append(kind)
    if not all_versions:
        sql += " AND NOT (d.kind = 'devdoc' AND d.version = '2026-03')"
    sql += ' ORDER BY score LIMIT ?'; args.append(limit * 8)
    rows = conn.execute(sql, args).fetchall(); conn.close()
    results = []; seen_titles = set()
    for rid, k, url, title, meta, excerpt, score in rows:
        meta = json.loads(meta or '{}')
        if not all_versions and k == 'devdoc' and meta.get('version') == '2026-03':
            continue
        key = (k, (title or '').lower())
        if k == 'devdoc' and key in seen_titles:
            continue
        seen_titles.add(key)
        results.append(dict(id=rid, kind=k, title=title, url=url, excerpt=excerpt, meta={a: b for a, b in meta.items() if b},
                            _rank=score * _weight(k, meta)))
    results.sort(key=lambda r: r['_rank'])
    for r in results:
        r.pop('_rank')
    return results[:limit]

SYNONYMS = {'text': ('sms',), 'texts': ('sms',), 'texting': ('sms',), 'duplicate': ('deduplicate',), 'duplicates': ('deduplicate',),
            'duplicated': ('duplicate', 'deduplicate'), 'dedupe': ('duplicate', 'deduplicate'), 'dupes': ('duplicate',),
            'ghl': ('gohighlevel', 'highlevel'), 'gohighlevel': ('highlevel',)}

def search(query, limit=8, kind=None, all_versions=False, partial=True):
    """Every word must match; if that finds fewer than `limit`, fill up with pages matching some of the words (partial_match)."""
    ensure_index()
    tokens = re.findall(r'\w+', query)
    if not tokens:
        return []
    limit = max(1, min(int(limit), 50))
    results = _query(' '.join('"' + t + '"' for t in tokens), limit, kind, all_versions)
    words = [t for t in tokens if t.lower() not in SEARCH_STOP and t.lower() not in INTENT]
    extra = [s for t in words for s in SYNONYMS.get(t.lower(), ()) if s not in {w.lower() for w in words}]
    if partial and len(results) < limit and words and (len(words) > 1 or len(words) < len(tokens) or extra):
        have = {r['id'] for r in results}
        for r in _query(' OR '.join('"' + t + '"' for t in words + extra), limit * 2, kind, all_versions):
            if r['id'] not in have and len(results) < limit:
                r['partial_match'] = True; results.append(r)
    return results

def _live_target(identifier):
    """(url, kind) for a HubSpot developer docs or knowledge base page given as a kb:/dev: id or a URL; else None."""
    from urllib.parse import urlsplit
    s = (identifier or '').strip()
    if s.startswith('kb:'):
        s = 'https://knowledge.hubspot.com/' + s[3:]
    elif s.startswith('dev:'):
        s = 'https://developers.hubspot.com/docs/' + s[4:]
    parts = urlsplit(s)
    path = parts.path.removesuffix('.md').rstrip('/')
    if parts.scheme not in ('http', 'https') or not re.fullmatch(r'/[A-Za-z0-9][A-Za-z0-9/_.-]*', path or '/') or '..' in path:
        return None
    if parts.hostname == 'knowledge.hubspot.com' and path.count('/') >= 2:
        return 'https://knowledge.hubspot.com' + path, 'kb'
    if parts.hostname == 'developers.hubspot.com' and path.startswith('/docs/'):
        return 'https://developers.hubspot.com' + path, 'devdoc'
    return None

def _read_unindexed(url, kind):
    from .livedocs import fetch_doc
    fetched = fetch_doc(url, kind)
    meta = {k: v for k, v in (fetched.get('meta') or {}).items() if v}
    rid = ('kb:' if kind == 'kb' else 'dev:') + url.split('.hubspot.com/', 1)[1].removeprefix('docs/')
    title = meta.pop('title', None) or rid.rsplit('/', 1)[-1].replace('-', ' ').capitalize()
    return dict(id=rid, kind=kind, url=url, title=title, meta=meta, text=fetched['text'], indexed=False,
                source='live from HubSpot' + (' (cached copy)' if fetched.get('cached') else ''), fetched_at=fetched.get('fetched_at'))

def read(identifier, live=False):
    """One document. Link-only HubSpot pages (public copy) are fetched from HubSpot when live is true."""
    ensure_index()
    conn = connect()
    target = _live_target(identifier)
    urls = {identifier, identifier.removesuffix('.md')} | ({target[0]} if target else set())
    marks = ','.join('?' * len(urls))
    row = conn.execute('SELECT id, kind, url, title, meta, text FROM records WHERE id = ? OR url IN (' + marks + ')',
                       (identifier, *urls)).fetchone()
    conn.close()
    if not row:
        if target and live:
            return _read_unindexed(*target)
        if target:
            raise ValueError('This HubSpot page is not in the index. Read it from HubSpot with: hshub docs read ' + identifier + ' --live')
        if '://' in identifier:
            raise ValueError('Only HubSpot documentation can be read here: developers.hubspot.com/docs/... and knowledge.hubspot.com/... '
                             'pages. Open other sites with your web fetch tool or a browser.')
        raise ValueError('Not in the local archive. Use an id or url from: hshub docs search QUERY')
    rid, kind, url, title, meta, text = row
    doc = dict(id=rid, kind=kind, url=url, title=title, meta=json.loads(meta or '{}'), text=text)
    if doc['meta'].get('link_only'):
        if live:
            from .livedocs import fetch_doc
            fetched = fetch_doc(url, kind)
            doc['text'] = fetched['text']; doc['source'] = 'live from HubSpot' + (' (cached copy)' if fetched.get('cached') else '')
            doc['fetched_at'] = fetched.get('fetched_at')
            doc['meta'].update({k: v for k, v in (fetched.get('meta') or {}).items() if v and k != 'title'})
            doc['meta'].pop('link_only', None)
        else:
            doc['link_only'] = True
            doc['how_to_read'] = ("Only the title and link are stored here (HubSpot's text is not redistributed). Read the page with "
                                  "`hshub docs read " + rid + " --live` (MCP: hubspot_docs_read with live=true), or open the url "
                                  'with your web fetch tool or a browser.')
    return doc

def status():
    out = {}
    for name, pattern in (('devdocs', 'devdocs/*.jsonl'), ('kb', 'kb/*.jsonl'), ('changelog', 'changelog/*.jsonl')):
        n = 0
        for f in glob.glob(str(DATA / pattern)):
            with open(f, encoding='utf-8') as fh:
                n += sum(1 for _ in fh)
        out[name] = n
    links = DATA / LINKS
    out['doc_links'] = 0
    if links.exists():
        with open(links, encoding='utf-8') as fh:
            out['doc_links'] = sum(1 for _ in fh)
    out['mode'] = ('archive' if out['devdocs'] or out['kb'] else
                   'links: HubSpot pages are listed with titles and links and read live on demand (hshub docs read ID --live)')
    out['playbooks'] = len(glob.glob(str(DATA / 'playbooks' / '**' / '*.md'), recursive=True))
    vids = set()  # unique videos; one video can be curated for two areas
    for f in glob.glob(str(DATA / 'videos' / '*.json')):
        try: vids |= {v.get('videoId') for v in json.loads(Path(f).read_text()) if isinstance(v, dict)}
        except (ValueError, AttributeError, TypeError): pass
    out['videos'] = len(vids - {None})
    cov = DATA / 'coverage.json'
    if cov.exists():
        out['coverage'] = {k: v for k, v in json.loads(cov.read_text()).items() if not isinstance(v, list)}
    out['index'] = str(index_path()); out['index_built'] = index_path().exists()
    return out
