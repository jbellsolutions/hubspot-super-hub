"""Stdio MCP server (JSON-RPC 2.0, newline framing, standard library only).

Runs alongside HubSpot's own remote MCP server (mcp.hubspot.com), not instead of it:
this one adds the full API catalog, the local docs and KB archive, playbooks, videos and
the dashboard map. Every tool but hubspot_call is read-only and offline except
hubspot_whoami. hubspot_call only plans unless execute is true.
"""
import json
import os
import sys
from . import __version__, catalog, knowledge, transport

S = dict(type='string'); I = dict(type='integer', minimum=1, maximum=200); B = dict(type='boolean'); O = dict(type='object')

def tool(name, description, properties=None, required=None):
    return dict(name=name, description=description,
                inputSchema=dict(type='object', properties=properties or {}, required=required or [], additionalProperties=False))

TOOLS = [
    tool('hubspot_operations', 'Search cataloged HubSpot API operations (from HubSpot\'s official OpenAPI specs) by words. '
         'Default track is latest (/2026-09/); set version to beta, legacy, all or an exact version.',
         dict(query=S, domain=S, version=S, limit=I)),
    tool('hubspot_domains', 'List API domains (contacts, deals, automation-v4, pages...) with operation counts per track.'),
    tool('hubspot_schema', 'Full detail for one operation: parameters, request body, responses, scopes, tier requirements, resolved component schemas.',
         dict(operation_id=S), ['operation_id']),
    tool('hubspot_call', 'Prepare or execute a documented HubSpot API request. execute defaults to false and returns the exact plan. '
         'Destructive operations (delete, archive, merge, GDPR delete) and external ones (send, publish, schedule, enroll, message a customer, change subscription status, contract or payment actions) also need confirm set to the digest from a dry run of the same request. Read the plan cautions first. '
         'Never bypasses token scopes or account permissions.',
         dict(operation_id=S, path_params=O, query=O, body={}, files=O, execute=B, confirm=S), ['operation_id']),
    tool('hubspot_docs_search', 'Search HubSpot knowledge: developer docs, English knowledge base, changelog, operator playbooks, video notes, skill guides and operations. '
         'kind filters to devdoc, kb, changelog, playbook, video, skill or operation. Results marked link_only are HubSpot pages stored as title and link: read them with hubspot_docs_read and live=true.',
         dict(query=S, kind=dict(type='string', enum=list(knowledge.KINDS)), limit=I, all_versions=B), ['query']),
    tool('hubspot_docs_read', 'Read one document by the id or url from a search result. Long texts page with offset and max_chars. '
         "live=true fetches a link_only HubSpot page from HubSpot's documentation site (one page, cached privately).",
         dict(id=S, offset=dict(type='integer', minimum=0), max_chars=dict(type='integer', minimum=500, maximum=100000), live=B), ['id']),
    tool('hubspot_doctor', 'Offline report of configuration and coverage. Never returns tokens and makes no API calls.'),
    tool('hubspot_whoami', 'One read-only live call (account info) proving which portal the token reaches, with an actionable fix on failure.'),
    tool('hubspot_dashboard', 'Direct HubSpot dashboard URL, menu path, skill and help articles for a page, so a browser agent opens it instead of hunting menus. '
         'Omit page to list pages; pass search to find pages by words. Routes are not live-verified per account: confirm the loaded page.',
         dict(page=S, search=S, resource_id=S, object_type=S, portal_id=S, host=S)),
    tool('hubspot_route', 'Given a job in plain words, return the best surface (API, HubSpot remote MCP, Agent CLI, dashboard), skill, operations and playbooks.',
         dict(job=S), ['job']),
    tool('hubspot_library', 'List curated playbooks (kind=playbooks) or videos (kind=videos), optionally by area or topic.',
         dict(kind=dict(type='string', enum=['playbooks', 'videos']), area=S, topic=S, limit=I), ['kind']),
]
READ_ONLY = {t['name'] for t in TOOLS} - {'hubspot_call'}
for _t in TOOLS:
    ro = _t['name'] in READ_ONLY
    _t['annotations'] = dict(readOnlyHint=ro, destructiveHint=not ro, idempotentHint=ro, openWorldHint=_t['name'] in ('hubspot_call', 'hubspot_whoami'))

PROTOCOLS = ('2024-11-05', '2025-03-26', '2025-06-18', '2025-11-25')
TYPES = {'string': str, 'integer': int, 'boolean': bool, 'object': dict}

def check_args(tool_def, args):
    if not isinstance(args, dict):
        raise ValueError('arguments must be an object')
    props = tool_def['inputSchema']['properties']
    extra = set(args) - set(props)
    if extra:
        raise ValueError('Unknown arguments: ' + ', '.join(sorted(extra)))
    for key in tool_def['inputSchema'].get('required', []):
        if key not in args:
            raise ValueError('Missing argument: ' + key)
    for key, value in args.items():
        kind = props[key].get('type'); expected = TYPES.get(kind)
        if expected and (not isinstance(value, expected) or (kind == 'integer' and isinstance(value, bool))):
            raise ValueError('Invalid argument type: ' + key)
        if 'enum' in props[key] and value not in props[key]['enum']:
            raise ValueError(key + ' must be one of ' + ', '.join(props[key]['enum']))

def invoke(name, args):
    t = next((t for t in TOOLS if t['name'] == name), None)
    if t is None:
        raise ValueError('Unknown tool')
    check_args(t, args)
    if name == 'hubspot_operations':
        rows = catalog.find(args.get('query', ''), args.get('domain'), args.get('version'))
        return dict(total=len(rows), operations=[catalog.brief(o) for o in rows[:args.get('limit', 40)]])
    if name == 'hubspot_domains':
        return catalog.domains()
    if name == 'hubspot_schema':
        return catalog.schema(args['operation_id'])
    if name == 'hubspot_call':
        from .executor import call
        return call(args['operation_id'], args.get('path_params'), args.get('query'), args.get('body'), bool(args.get('execute')),
                    args.get('files'), args.get('confirm'))
    if name == 'hubspot_docs_search':
        return knowledge.search(args['query'], args.get('limit', 8), args.get('kind'), bool(args.get('all_versions')))
    if name == 'hubspot_docs_read':
        doc = knowledge.read(args['id'], live=bool(args.get('live'))); text = doc.pop('text'); start = args.get('offset', 0); size = args.get('max_chars', 24000)
        doc.update(offset=start, total_chars=len(text), text=text[start:start + size])
        if start + size < len(text):
            doc['next_offset'] = start + size
        return doc
    if name == 'hubspot_doctor':
        from .account import doctor
        return doctor()
    if name == 'hubspot_whoami':
        from .account import whoami
        return whoami()
    if name == 'hubspot_dashboard':
        from . import dashboard
        if args.get('search'):
            return [{k: p.get(k) for k in ('key', 'title', 'menu_path', 'confidence')} for p in dashboard.find(args['search'])]
        if not args.get('page'):
            return dashboard.pages()
        return dashboard.page(args['page'], args.get('resource_id'), args.get('portal_id'), args.get('object_type'), args.get('host'))
    if name == 'hubspot_route':
        from .library import route
        return route(args['job'])
    if name == 'hubspot_library':
        from .library import playbooks, videos
        return playbooks(args.get('area')) if args['kind'] == 'playbooks' else videos(args.get('area'), args.get('topic'), args.get('limit', 30))

def _error_text(exc):
    # Never echo request headers or URLs with credentials; HubSpot error bodies carry message, category and correlationId only.
    if isinstance(exc, transport.APIError):
        from .account import HINTS
        body = exc.body if isinstance(exc.body, dict) else {}
        safe = {k: body.get(k) for k in ('message', 'category', 'correlationId', 'errors') if body.get(k)}
        return json.dumps(dict(error='HubSpot API error', http_status=exc.status, response=safe, hint=HINTS.get(exc.status)), ensure_ascii=False)
    if isinstance(exc, ConnectionError):
        return 'Network error reaching the HubSpot API'
    if isinstance(exc, (ValueError, KeyError, FileNotFoundError)):
        return str(exc)
    return 'Tool failed (' + exc.__class__.__name__ + ')'

def _instructions():
    """Always-on guidance Claude Code puts in the system prompt, so a bare "here is my key" still gets the safe path."""
    from .paths import ROOT
    cli = '"%s" "%s"' % (sys.executable, ROOT / 'hshub.py') if os.name == 'nt' else str(ROOT / 'hshub')
    return ('HubSpot Super Hub. The user is a business owner, usually not technical: plain words, do the work, ask only for approvals. '
            'For any HubSpot request (a question, a GoHighLevel move, connecting an account, or a HubSpot key that starts with pat-) '
            'use the hubspot-operator skill first. Search before calling, dry-run before executing, and verify the portal with '
            'hubspot_whoami before writes. Connecting: never use, save or repeat a key pasted into the chat. Walk the user through a '
            'service key (HubSpot > Development > Keys > Service keys, read-only scopes; never Private Apps) click by click as in '
            '%s section 4B, then run: %s connect --from-clipboard' % (ROOT / 'AGENTS.md', cli))

def dispatch(message):
    if not isinstance(message, dict) or message.get('jsonrpc') != '2.0':
        return dict(jsonrpc='2.0', id=None, error=dict(code=-32600, message='Invalid Request'))
    method = message.get('method'); ident = message.get('id')
    if method == 'initialize':
        asked = (message.get('params') or {}).get('protocolVersion')
        result = dict(protocolVersion=asked if asked in PROTOCOLS else PROTOCOLS[-1], capabilities={'tools': {'listChanged': False}},
                      serverInfo={'name': 'hubspot-super-hub', 'version': __version__},
                      instructions=_instructions())
    elif method == 'ping':
        result = {}
    elif method == 'tools/list':
        result = {'tools': TOOLS}
    elif method == 'tools/call':
        params = message.get('params') or {}
        try:
            from .bootstrap import refresh_saved
            refresh_saved()
            value = invoke(params.get('name'), params.get('arguments') or {})
            result = {'content': [{'type': 'text', 'text': json.dumps(value, ensure_ascii=False, default=str)}], 'isError': False}
        except Exception as exc:  # noqa: BLE001 - every failure becomes a tool error, never a crash
            result = {'content': [{'type': 'text', 'text': _error_text(exc)}], 'isError': True}
    elif isinstance(method, str) and method.startswith('notifications/'):
        return None
    else:
        return dict(jsonrpc='2.0', id=ident, error=dict(code=-32601, message='Method not found')) if 'id' in message else None
    return dict(jsonrpc='2.0', id=ident, result=result) if 'id' in message else None

def main():
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            response = dispatch(json.loads(line))
        except ValueError:
            response = dict(jsonrpc='2.0', id=None, error=dict(code=-32700, message='Parse error'))
        if response is not None:
            sys.stdout.write(json.dumps(response, ensure_ascii=False) + '\n'); sys.stdout.flush()

if __name__ == '__main__':
    main()
