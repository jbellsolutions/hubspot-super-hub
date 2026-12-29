"""Operation catalog generated from HubSpot's official public OpenAPI specs.

Each operation ID is `DOMAIN@VERSION:METHOD-PATH-SLUG`, for example
`contacts@2026-09:post-crm-objects-contacts-search`. Tracks follow HubSpot's own labels:
  latest  the version HubSpot marks LATEST (usually /2026-09/; some APIs, e.g. Forms, are v3)
  beta    developer previews (/2027-03-beta/, workflows v4); shapes may change without notice
  legacy  older semantic versions (v1, v3, v4) marked STABLE; supported until HubSpot's sunset (Sept 2027)
Search defaults to latest plus the previews of APIs that have no latest version (workflows,
forecasts). Superseded dated GA versions (2025-09, older 2026-03) are not cataloged.
"""
import json
import re
from .paths import DATA

METHODS = {'get', 'post', 'put', 'patch', 'delete'}
TRACKS = ('latest', 'beta', 'legacy')
EXCLUDED_APIS = {('Test', 'At Debug')}
COLLIDING = {'Contracts', 'Meetings'}
CANONICAL_DOMAINS = ('custom-objects', 'associations', 'properties', 'pipelines', 'contacts', 'companies', 'deals', 'tickets')
SCOPE_TOKENS = {'crm-owners': 'owners', 'custom-objects': 'custom', 'line-items': 'line_items', 'feedback-submissions': 'feedback_submissions',
                'commerce-payments': 'commercepayments', 'commerce-subscriptions': 'subscriptions', 'deal-splits': 'deal_splits',
                'goal-targets': 'goals', 'crm-meetings': 'meetings', 'crm-contracts': 'contracts', 'postal-mail': 'postal_mail'}

def slug(text):
    return re.sub(r'[^a-z0-9]+', '-', str(text).lower()).strip('-')

def domain_for(group, name):
    return slug(group) + '-' + slug(name) if name in COLLIDING else slug(name)

def track_for(version, stage):
    if stage == 'LATEST':
        return 'latest'
    if stage == 'DEVELOPER_PREVIEW' or str(version).endswith('-beta'):
        return 'beta'
    if re.fullmatch(r'\d+', str(version)):
        return 'legacy'
    return None  # superseded dated GA version

def selected_versions(index):
    """Yield (group, name, domain, version-record, track) for the versions this catalog keeps."""
    for api in index.get('results', []):
        group, name = api.get('group'), api.get('name')
        if (group, name) in EXCLUDED_APIS:
            continue
        for v in api.get('versions', []):
            track = track_for(v.get('version'), v.get('stage'))
            if track and v.get('openApi'):
                yield group, name, domain_for(group, name), v, track

def op_slug(method, path, version):
    segs = [s for s in path.split('/') if s and s != str(version) and not re.fullmatch(r'v\d+', s)]
    return method.lower() + '-' + slug('-'.join(segs).replace('{', '').replace('}', ''))

def spec_file(domain, version):
    return DATA / 'upstream' / 'specs' / domain / (str(version) + '.json')

def _deref(node, spec, depth=0):
    while isinstance(node, dict) and str(node.get('$ref', '')).startswith('#/') and depth < 20:
        value = spec
        for part in node['$ref'][2:].split('/'):
            value = value.get(part.replace('~1', '/').replace('~0', '~'), {}) if isinstance(value, dict) else {}
        node = value; depth += 1
    return node

def _scopes(security, domain):
    """HubSpot lists each scope as its own alternative (any one grants access). Keep the ones about this API."""
    alternatives = [sorted(vals or []) for req in security for vals in req.values()]
    flat = sorted({s for alt in alternatives for s in alt})
    logic = 'any' if all(len(a) <= 1 for a in alternatives) else 'all'
    if len(flat) <= 8:
        return flat, len(flat), logic
    token = SCOPE_TOKENS.get(domain, domain.replace('-', '_'))
    relevant = [s for s in flat if token in s.split('.') or token in s] or [s for s in flat if token.rstrip('s') in s]
    return (relevant or flat[:8])[:12], len(flat), logic

def build():
    index = json.loads((DATA / 'upstream' / 'specs-index.json').read_text())
    has_latest = {(a['group'], a['name']) for a in index.get('results', []) for v in a.get('versions', []) if v.get('stage') == 'LATEST'}
    operations = []; seen = set()
    for group, name, domain, v, track in selected_versions(index):
        version = str(v['version']); path_file = spec_file(domain, version)
        if not path_file.exists():
            continue
        spec = json.loads(path_file.read_text())
        tiers = spec.get('info', {}).get('x-hubspot-product-tier-requirements') or v.get('requirements') or {}
        default = track == 'latest' or ((group, name) not in has_latest and track == 'beta')
        for path, item in spec.get('paths', {}).items():
            shared = item.get('parameters', [])
            for method, op in item.items():
                if method not in METHODS:
                    continue
                base = f'{domain}@{version}:{op_slug(method, path, version)}'
                oid = base; n = 2
                while oid in seen:
                    oid = f'{base}-{n}'; n += 1
                seen.add(oid)
                security = op.get('security', spec.get('security', []))
                scopes, scope_total, scope_logic = _scopes(security, domain)
                body = _deref(op.get('requestBody') or {}, spec)
                params = []
                for raw in shared + op.get('parameters', []):
                    prm = _deref(raw, spec)
                    if isinstance(prm, dict) and prm.get('in') in ('path', 'query'):
                        params.append(dict(name=prm.get('name'), where=prm['in'], required=bool(prm.get('required'))))
                summary = op.get('summary') or re.sub(r'(?<!^)(?=[A-Z])', ' ', op.get('operationId') or '').split('_')[0].strip() or (op.get('description') or '')[:80]
                operations.append(dict(
                    id=oid, domain=domain, group=group, api=name, version=version, track=track, stage=v.get('stage'), default=default,
                    method=method.upper(), path=path, summary=summary, description=(op.get('description') or '')[:300],
                    operationId=op.get('operationId'), tags=op.get('tags', []), deprecated=bool(op.get('deprecated')),
                    params=params, has_body=bool(body), body_required=bool(isinstance(body, dict) and body.get('required')),
                    content_types=sorted((body.get('content') or {}).keys()) if isinstance(body, dict) else [],
                    auth=bool(security), scopes=scopes, scope_logic=scope_logic, scope_alternatives=scope_total,
                    user_level_auth=op.get('x-hubspot-user-level-auth'), rate_limit_exemptions=op.get('x-hubspot-rate-limit-exemptions'),
                    tiers=tiers, banner=v.get('documentationBanner'), source=str(path_file.relative_to(DATA))))
    operations.sort(key=lambda o: (o['domain'], TRACKS.index(o['track']), o['version'], o['path'], o['method']))
    # The same generic endpoint (e.g. PUT /crm/objects/{version}/{objectType}/{objectId}/associations/...) is published in
    # many object specs. Keep one canonical copy in search results; the others point to it.
    first = {}
    rank = {d: i for i, d in enumerate(CANONICAL_DOMAINS)}
    for o in sorted(operations, key=lambda o: (rank.get(o['domain'], len(rank)), o['domain'])):
        key = (o['method'], o['path'], o['version'])
        if key in first:
            o['duplicate_of'] = first[key]
        else:
            first[key] = o['id']
    (DATA / 'operations.json').write_text('[\n' + ',\n'.join(json.dumps(o, ensure_ascii=False, separators=(',', ':')) for o in operations) + '\n]\n')
    _cache.clear()
    return len(operations)

_cache = {}

def all_operations():
    if 'ops' not in _cache:
        p = DATA / 'operations.json'
        if not p.exists():
            build()
        _cache['ops'] = json.loads(p.read_text())
    return _cache['ops']

def _matches_track(o, version):
    if version in (None, '', 'default'):
        return o.get('default', o['track'] == 'latest')
    if version == 'all':
        return True
    if version in TRACKS:
        return o['track'] == version
    return o['version'] == version.lstrip('v')

SYNONYMS = {'workflow': 'flows', 'workflows': 'flows', 'automation': 'flows', 'segment': 'lists', 'segments': 'lists', 'list': 'lists',
            'user': 'users', 'owner': 'owners', 'record': 'objects', 'records': 'objects', 'upsert': 'upsert', 'delete': 'archive'}

def _score(o, terms):
    fields = ((o['domain'].replace('-', ' ') + ' ' + o['api'].lower(), 6), (o['path'].lower(), 4), (o['summary'].lower(), 4),
              (' '.join(o['tags']).lower(), 2), (o['id'].lower(), 1), ((o.get('description') or '').lower(), 1))
    total = 0
    for term in terms:
        alts = {term, term.rstrip('s'), SYNONYMS.get(term, term)}
        if '.' in term:
            best = 5 if any(term in s for s in o['scopes']) else 0
        else:
            best = max((w for text, w in fields if any(a and a in text for a in alts)), default=0)
        if not best:
            return 0
        total += best
    return total

def find(query='', domain=None, version=None):
    terms = [t for t in re.split(r'\s+', query.lower().strip()) if t]
    rows = []
    for o in all_operations():
        if domain and o['domain'] != domain:
            continue
        if not domain and o.get('duplicate_of'):
            continue
        if not _matches_track(o, version):
            continue
        score = _score(o, terms) if terms else 1
        if score:
            rows.append((score, o))
    rows.sort(key=lambda x: (-x[0], x[1]['deprecated'], TRACKS.index(x[1]['track']), len(x[1]['path']), x[1]['id']))
    return [o for _, o in rows]

def brief(o):
    row = {k: o[k] for k in ('id', 'method', 'path', 'summary', 'track')}
    row['scopes'] = o['scopes'] if o['scope_alternatives'] <= len(o['scopes']) else o['scopes'] + [f'(any one of {o["scope_alternatives"]} accepted)']
    if o['version'].endswith('-beta') or o['track'] == 'beta':
        row['beta'] = True
    if o['deprecated']:
        row['deprecated'] = True
    return row

def spec_operation(op):
    """(spec, raw operation, shared path parameters) for a cataloged operation."""
    spec = json.loads((DATA / op['source']).read_text())
    item = spec['paths'][op['path']]
    return spec, item[op['method'].lower()], item.get('parameters', [])

def get(operation_id):
    for o in all_operations():
        if o['id'] == operation_id:
            return o
    raise ValueError('Unknown operation ID. Search with: hshub ops QUERY (add --version beta, legacy or all to widen)')

def domains():
    counts = {}
    for o in all_operations():
        d = counts.setdefault(o['domain'], {'group': o['group'], 'api': o['api'], 'latest': 0, 'beta': 0, 'legacy': 0, 'versions': set()})
        d[o['track']] += 1; d['versions'].add(o['version'])
    return {k: {**v, 'versions': sorted(v['versions'])} for k, v in sorted(counts.items())}

def schema(operation_id):
    op = get(operation_id)
    spec, original, shared = spec_operation(op)
    security = original.get('security', spec.get('security', []))
    operation = {**op, 'description': original.get('description', ''), 'parameters': shared + original.get('parameters', []),
                 'requestBody': original.get('requestBody'), 'responses': original.get('responses', {}),
                 'all_scope_alternatives': sorted({s for req in security for vals in req.values() for s in (vals or [])})}
    schemas = {}; pending = [operation]; seen = set()
    comps = spec.get('components', {}).get('schemas', {})
    while pending:
        node = pending.pop()
        if isinstance(node, list):
            pending.extend(node)
        elif isinstance(node, dict):
            ref = node.get('$ref', '')
            if ref.startswith('#/components/schemas/') and ref not in seen:
                seen.add(ref); name = ref.rsplit('/', 1)[-1]
                if name in comps:
                    schemas[name] = comps[name]; pending.append(comps[name])
            pending.extend(node.values())
    return dict(operation=operation, components=dict(schemas=schemas), base_url='https://api.hubapi.com',
                scope_note='HubSpot lists scopes as alternatives: a token needs any one listed scope that fits the object, plus the account tier.',
                docs_hint='Search the developer docs: hshub docs search "' + op['summary'] + '"')
