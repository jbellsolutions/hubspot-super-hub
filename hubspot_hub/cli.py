"""hshub: HubSpot operator command line (standard library only).

Discovery and docs commands are offline. `whoami`, the `crm` read helpers and
`call --execute` contact the HubSpot API with the configured token.
"""
import argparse
import json
import re
import sys
from pathlib import Path
from . import __version__, catalog, knowledge, transport

def out(data):
    print(json.dumps(data, indent=2, ensure_ascii=False, default=str))

def _json_arg(value, name):
    if value is None:
        return None
    try:
        return json.loads(Path(value[1:]).expanduser().read_text() if value.startswith('@') else value)
    except (OSError, ValueError) as exc:
        raise ValueError(f'{name} must be JSON or @file ({exc.__class__.__name__})')

def _op_for(method, pattern, prefer=('custom-objects',)):
    """Find a latest-track operation by method and path regex (no hardcoded IDs)."""
    rx = re.compile(pattern)
    rows = [o for o in catalog.all_operations() if o['track'] == 'latest' and o['method'] == method and rx.search(o['path'])]
    if not rows:
        raise ValueError('No cataloged operation matches ' + method + ' ' + pattern + '; run scripts/import_specs.py')
    rows.sort(key=lambda o: (o['domain'] not in prefer, o['deprecated'], o['id']))
    return rows[0]['id']

OBJECT_ALIASES = {'contact': 'contacts', 'company': 'companies', 'deal': 'deals', 'ticket': 'tickets', 'lead': 'leads', 'note': 'notes',
                  'task': 'tasks', 'call': 'calls', 'email': 'emails', 'meeting': 'meetings', 'product': 'products', 'quote': 'quotes',
                  'line_item': 'line_items', 'line-item': 'line_items', 'invoice': 'invoices', 'order': 'orders', 'cart': 'carts'}

def _object(name):
    name = name.strip().lower()
    return OBJECT_ALIASES.get(name, name)

def _filters(items):
    filters = []
    for raw in items or []:
        prop, sep, rest = raw.partition(':')
        op, sep2, value = rest.partition(':')
        op = op.upper()
        if not sep or not op:
            raise ValueError('Filter format is property:OPERATOR[:value], e.g. email:EQ:a@b.com or createdate:GTE:2026-01-01')
        f = {'propertyName': prop, 'operator': op}
        if op in ('IN', 'NOT_IN'):
            f['values'] = [v for v in value.split(',') if v]
        elif op == 'BETWEEN':
            low, _, high = value.partition('..'); f['value'] = low; f['highValue'] = high
        elif op not in ('HAS_PROPERTY', 'NOT_HAS_PROPERTY'):
            if not sep2:
                raise ValueError('Operator ' + op + ' needs a value')
            f['value'] = value
        filters.append(f)
    return filters

def _csv(value):
    return [v.strip() for v in value.split(',') if v.strip()] if value else None

def _run(operation_id, path_params=None, query=None, body=None):
    from .executor import call
    return call(operation_id, path_params, query, body, execute=True)['result']

def crm(args):
    obj = _object(args.object) if getattr(args, 'object', None) else None
    if args.crm_cmd == 'get':
        query = {k: v for k, v in (('properties', _csv(args.properties)), ('associations', _csv(args.associations)),
                                   ('idProperty', args.id_property), ('archived', 'true' if args.archived else None)) if v}
        return _run(_op_for('GET', r'^/crm/objects/[^/]+/\{objectType\}/\{objectId\}$'), {'objectType': obj, 'objectId': args.id}, query)
    if args.crm_cmd == 'search':
        body = {'limit': args.limit}
        if args.filter:
            body['filterGroups'] = [{'filters': _filters(args.filter)}]
        if args.text:
            body['query'] = args.text
        if args.properties:
            body['properties'] = _csv(args.properties)
        if args.sort:
            desc = args.sort.startswith('-'); body['sorts'] = [{'propertyName': args.sort.lstrip('-'), 'direction': 'DESCENDING' if desc else 'ASCENDING'}]
        if args.after:
            body['after'] = args.after
        return _run(_op_for('POST', r'^/crm/objects/[^/]+/\{objectType\}/search$'), {'objectType': obj}, None, body)
    if args.crm_cmd == 'list':
        query = {k: v for k, v in (('limit', args.limit), ('after', args.after), ('properties', _csv(args.properties))) if v}
        return _run(_op_for('GET', r'^/crm/objects/[^/]+/\{objectType\}$'), {'objectType': obj}, query)
    if args.crm_cmd == 'properties':
        res = _run(_op_for('GET', r'^/crm/properties/[^/]+/\{objectType\}$', ('properties',)), {'objectType': obj})
        rows = (res.get('data') or {}).get('results', [])
        if args.full:
            return res
        return dict(object=obj, total=len(rows), properties=[{k: p.get(k) for k in ('name', 'label', 'type', 'fieldType', 'groupName', 'hubspotDefined', 'calculated')}
                                                            for p in rows])
    if args.crm_cmd == 'pipelines':
        return _run(_op_for('GET', r'^/crm/pipelines/[^/]+/\{objectType\}$', ('pipelines',)), {'objectType': obj})
    if args.crm_cmd == 'owners':
        query = {k: v for k, v in (('email', args.email), ('limit', args.limit)) if v}
        return _run(_op_for('GET', r'^/crm/owners/[^/]+/?$', ('crm-owners',)), None, query)
    if args.crm_cmd == 'schemas':
        return _run(_op_for('GET', r'^/crm-object-schemas/[^/]+/schemas$|^/crm/[^/]*schemas[^/]*/[^/]+/schemas$', ('schemas',)))
    raise ValueError('Unknown crm command')

def build_parser():
    ap = argparse.ArgumentParser(prog='hshub', description='HubSpot operator toolkit: API catalog, docs, dashboard map, MCP.')
    ap.add_argument('--portal', help='Portal (Hub) ID for this command; overrides HSHUB_PORTAL_ID')
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('version', help='Print the toolkit version')
    sub.add_parser('doctor', help='Offline report: configuration and coverage (no network, no secrets)')
    sub.add_parser('whoami', help='One read-only live call proving which portal the token reaches')
    c = sub.add_parser('connect', help='Save a token privately: hidden prompt, or --from-clipboard after the user clicks Copy in HubSpot')
    c.add_argument('--credentials-file')
    c.add_argument('--from-clipboard', action='store_true', help='Save the key the user just copied (never shown), then check the account')
    c.add_argument('--app-host', help='HubSpot app host if not app.hubspot.com (whoami fills it in when it can)')
    c.add_argument('--no-verify', action='store_true', help='With --from-clipboard: save without the read-only whoami check')
    c.add_argument('--set-portal', metavar='HUB_ID', help='Save the Hub ID the user read in HubSpot (account name, upper right) next to the saved key')
    o = sub.add_parser('ops', aliases=['operations'], help='Search cataloged API operations')
    o.add_argument('query', nargs='?', default=''); o.add_argument('--domain'); o.add_argument('--limit', type=int, default=30)
    o.add_argument('--version', default='default', help='default (latest plus preview-only APIs), latest, beta, legacy, all, or an exact version such as 2026-09 or v3')
    sub.add_parser('domains', help='List API domains with operation counts per track')
    s = sub.add_parser('schema', help='Full operation detail with resolved component schemas'); s.add_argument('operation_id')
    k = sub.add_parser('call', help='Plan (default) or execute a documented operation')
    k.add_argument('operation_id'); k.add_argument('--path', default='{}', help='JSON path params'); k.add_argument('--query', default='{}', help='JSON query params')
    k.add_argument('--body', help='JSON body or @file'); k.add_argument('--files', default='{}', help='Multipart files JSON: field to path or list of paths')
    k.add_argument('--execute', action='store_true', help='Send it. Without this only the plan is printed.')
    k.add_argument('--confirm', help='Digest from a dry run; required for destructive and external (send, publish, enroll, money) operations')
    d = sub.add_parser('docs', help='Search and read the local documentation archive'); dsub = d.add_subparsers(dest='docs_cmd', required=True)
    ds = dsub.add_parser('search'); ds.add_argument('query'); ds.add_argument('--limit', type=int, default=8)
    ds.add_argument('--kind', choices=knowledge.KINDS); ds.add_argument('--all-versions', action='store_true', help='Include superseded 2026-03 reference pages')
    dr = dsub.add_parser('read'); dr.add_argument('id', help='Result id (kb:..., dev:..., playbook:...) or url')
    dr.add_argument('--offset', type=int, default=0); dr.add_argument('--max-chars', type=int, default=24000)
    dr.add_argument('--live', action='store_true', help="Fetch a link-only HubSpot page from HubSpot's site (public copy)")
    dsub.add_parser('status'); dsub.add_parser('reindex')
    op = sub.add_parser('open', help='Dashboard URL, menu path and help for a page (no PAGE lists pages)')
    op.add_argument('page', nargs='?'); op.add_argument('--id', dest='resource_id'); op.add_argument('--object-type')
    op.add_argument('--host', help='App host, e.g. app-eu1.hubspot.com'); op.add_argument('--search', help='Find pages by words')
    op.add_argument('--portal', help='Hub ID (account menu); defaults to the connected account')
    r = sub.add_parser('route', help='Which surface and skill to use for a job'); r.add_argument('job', nargs='+')
    pb = sub.add_parser('playbooks', help='List best-practice playbooks'); pb.add_argument('--area')
    v = sub.add_parser('videos', help='List curated videos'); v.add_argument('--area'); v.add_argument('--topic'); v.add_argument('--limit', type=int, default=30)
    sub.add_parser('mcp', help='Run the stdio MCP server')
    cr = sub.add_parser('crm', help='Read helpers for CRM records (live API, read-only)'); csub = cr.add_subparsers(dest='crm_cmd', required=True)
    g = csub.add_parser('get'); g.add_argument('object'); g.add_argument('id'); g.add_argument('--properties'); g.add_argument('--associations')
    g.add_argument('--id-property', help='Look up by a unique property such as email'); g.add_argument('--archived', action='store_true')
    se = csub.add_parser('search'); se.add_argument('object'); se.add_argument('--filter', action='append', help='property:OPERATOR[:value] (ANDed)')
    se.add_argument('--text', help='Default-searchable-property text query'); se.add_argument('--properties'); se.add_argument('--sort', help='property or -property')
    se.add_argument('--limit', type=int, default=20); se.add_argument('--after')
    li = csub.add_parser('list'); li.add_argument('object'); li.add_argument('--limit', type=int, default=20); li.add_argument('--after'); li.add_argument('--properties')
    pr = csub.add_parser('properties'); pr.add_argument('object'); pr.add_argument('--full', action='store_true')
    pi = csub.add_parser('pipelines'); pi.add_argument('object')
    ow = csub.add_parser('owners'); ow.add_argument('--email'); ow.add_argument('--limit', type=int, default=100)
    csub.add_parser('schemas', help='Custom object schemas')
    return ap

def _api_error(exc):
    from .account import HINTS
    body = exc.body if isinstance(exc.body, dict) else {'message': str(exc.body)[:500]}
    safe = {k: body.get(k) for k in ('status', 'message', 'category', 'subCategory', 'correlationId', 'errors', 'context') if body.get(k)}
    return dict(error='HubSpot API error', http_status=exc.status, response=safe, hint=HINTS.get(exc.status))

def main(argv=None):
    args = build_parser().parse_args(argv)
    import os
    if args.portal:
        if not re.fullmatch(r'\d{1,12}', args.portal):
            print('--portal must be the numeric Hub ID', file=sys.stderr); return 2
        os.environ['HSHUB_PORTAL_ID'] = args.portal
    try:
        if args.cmd == 'version':
            out({'hshub': __version__}); return 0
        if args.cmd == 'doctor':
            from .account import doctor
            out(doctor()); return 0
        if args.cmd == 'whoami':
            from .account import whoami
            res = whoami(); out(res); return 0 if res.get('connected') and not res.get('portal_mismatch') else 1
        if args.cmd == 'connect':
            from .connect import connect, connect_from_clipboard, set_portal
            if args.set_portal:
                return set_portal(args.set_portal, args.credentials_file)
            if args.from_clipboard:
                return connect_from_clipboard(args.credentials_file, args.portal or '', args.app_host, not args.no_verify)
            return connect(args.credentials_file)
        if args.cmd in ('ops', 'operations'):
            rows = catalog.find(args.query, args.domain, args.version)
            out(dict(total=len(rows), track=args.version, operations=[catalog.brief(o) for o in rows[:max(1, args.limit)]])); return 0
        if args.cmd == 'domains':
            out(catalog.domains()); return 0
        if args.cmd == 'schema':
            out(catalog.schema(args.operation_id)); return 0
        if args.cmd == 'call':
            from .executor import call
            out(call(args.operation_id, _json_arg(args.path, '--path'), _json_arg(args.query, '--query'), _json_arg(args.body, '--body'),
                     args.execute, _json_arg(args.files, '--files') or None, args.confirm)); return 0
        if args.cmd == 'docs':
            if args.docs_cmd == 'search':
                out(knowledge.search(args.query, args.limit, args.kind, args.all_versions)); return 0
            if args.docs_cmd == 'read':
                doc = knowledge.read(args.id, live=args.live); text = doc.pop('text')
                doc.update(offset=args.offset, total_chars=len(text), text=text[args.offset:args.offset + max(500, args.max_chars)])
                if args.offset + args.max_chars < len(text):
                    doc['next_offset'] = args.offset + args.max_chars
                out(doc); return 0
            if args.docs_cmd == 'status':
                out(knowledge.status()); return 0
            if args.docs_cmd == 'reindex':
                out({'indexed': knowledge.rebuild()}); return 0
        if args.cmd == 'open':
            from . import dashboard
            if args.search:
                out([{k: p.get(k) for k in ('key', 'title', 'menu_path', 'confidence')} for p in dashboard.find(args.search)]); return 0
            out(dashboard.page(args.page, args.resource_id, args.portal, args.object_type, args.host) if args.page else dashboard.pages()); return 0
        if args.cmd == 'route':
            from .library import route
            out(route(' '.join(args.job))); return 0
        if args.cmd == 'playbooks':
            from .library import playbooks
            out(playbooks(args.area)); return 0
        if args.cmd == 'videos':
            from .library import videos
            out(videos(args.area, args.topic, args.limit)); return 0
        if args.cmd == 'mcp':
            from .mcp import main as mcp_main
            mcp_main(); return 0
        if args.cmd == 'crm':
            out(crm(args)); return 0
    except transport.APIError as exc:
        out(_api_error(exc)); return 1
    except ConnectionError as exc:
        print('Network error: ' + str(exc), file=sys.stderr); return 1
    except (ValueError, KeyError, FileNotFoundError) as exc:
        print('Error: ' + str(exc), file=sys.stderr); return 1
    return 2

if __name__ == '__main__':
    sys.exit(main())
