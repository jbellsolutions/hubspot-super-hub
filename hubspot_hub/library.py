"""Browse the curated best-practice playbooks, the video library and the routing table."""
import glob
import json
import re
from pathlib import Path
from .paths import DATA, PKG_DATA
from .knowledge import _front_matter

def playbooks(area=None):
    out = []
    for f in sorted(glob.glob(str(DATA / 'playbooks' / '**' / '*.md'), recursive=True)):
        rel = Path(f).relative_to(DATA / 'playbooks').with_suffix('').as_posix()
        if area and not rel.startswith(area):
            continue
        meta = _front_matter(Path(f).read_text(encoding='utf-8'))
        out.append(dict(id='playbook:' + rel, title=meta.get('title') or rel, area=meta.get('area') or rel.split('/')[0],
                        tiers=meta.get('tiers'), topics=meta.get('topics'), updated=meta.get('updated'), sources=len(meta.get('sources') or [])))
    return out

def videos(area=None, topic=None, limit=50):
    out = []
    for f in sorted(glob.glob(str(DATA / 'videos' / '*.json'))):
        try:
            rows = json.loads(Path(f).read_text(encoding='utf-8'))
        except ValueError:
            continue
        for v in rows if isinstance(rows, list) else []:
            if area and v.get('area') != area:
                continue
            if topic and not any(topic.lower() in t.lower() for t in v.get('topics') or []) and topic.lower() not in (v.get('title') or '').lower():
                continue
            out.append({k: v.get(k) for k in ('videoId', 'url', 'title', 'channel', 'published', 'area', 'topics', 'level', 'ui_era', 'summary', 'takeaways')})
    if not area:  # the same video can be curated for two areas; list it once
        seen = {}
        for v in out:
            if v['videoId'] in seen:
                if v.get('area') not in seen[v['videoId']]['areas']:
                    seen[v['videoId']]['areas'].append(v.get('area'))
            else:
                v['areas'] = [v.get('area')]; seen[v['videoId']] = v
        out = list(seen.values())
    out.sort(key=lambda v: v.get('published') or '', reverse=True)
    return out[:limit]

def routes():
    p = PKG_DATA / 'capabilities.json'
    return json.loads(p.read_text()) if p.exists() else {'capabilities': []}

STOP = {'a', 'an', 'the', 'and', 'or', 'of', 'to', 'in', 'on', 'for', 'with', 'my', 'our', 'this', 'that', 'is', 'are', 'be', 'do',
        'how', 'what', 'who', 'i', 'we', 'it', 'from', 'into', 'by', 'at', 'all', 'new', 'up', 'can', 'please', 'want', 'need',
        'set', 'setup', 'get', 'make', 'use', 'using', 'last', 'give', 'me', 'us', 'them', 'each', 'every', 'any', 'some', 'should',
        'hubspot', 'did', 'does', 'like', 'why', 'when', 'where', 'which'}

SUFFIXES = ('ations', 'ation', 'ings', 'ing', 'ied', 'ies', 'ed', 'es', 's', 'e')

def _stem(word):
    """Crude suffix stripping, applied the same way to jobs and keywords: duplicated/duplicates -> duplicat."""
    for suffix in SUFFIXES:
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            return word[:-len(suffix)] + ('y' if suffix in ('ied', 'ies') else '')
    return word

def _words(text):
    return {_stem(w) for w in re.findall(r'[a-z0-9]+', text.lower()) if w not in STOP}

def route(job):
    """Rank capabilities by the rarity-weighted overlap between the job's words and each row's words."""
    import math
    caps = routes().get('capabilities', [])
    bags = [_words(' '.join([c.get('capability', ''), c.get('area', ''), ' '.join(c.get('keywords', []))])) for c in caps]
    df = {}
    for bag in bags:
        for w in bag:
            df[w] = df.get(w, 0) + 1
    words = _words(job)
    scored = []
    for c, bag in zip(caps, bags):
        score = 0.0
        for w in words:
            if w in bag:
                score += math.log((len(caps) + 1) / df[w])
        if score:
            scored.append((score, c))
    scored.sort(key=lambda x: -x[0])
    best = [dict(c, score=round(sc, 2)) for sc, c in scored[:5]]
    return dict(job=job, matches=best, rule='Prefer the documented API for data work, HubSpot\'s remote MCP for conversational reads and reviewed writes, '
                'the Agent CLI only with the owner\'s yes, and the dashboard (hubspot-browser) for authoring no API exposes.')
