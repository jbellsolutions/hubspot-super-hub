"""Prepare documented HubSpot operations, validate inputs, and execute explicitly.

Without `execute` nothing is sent: you get the exact request plan. Writes need
`execute`. Destructive operations (DELETE, archive, merge, GDPR delete, purge) and
external ones (sending or scheduling email, publishing pages or posts, enrolling records
in sequences or workflows, messaging customers, changing subscription status, money
actions on contracts, payments and subscriptions) also need `confirm` set to the digest
printed by a dry run of the identical request, the same safety model HubSpot's Agent CLI
uses. The digest is a planning guard, not approval: the user's task scope decides whether
such an action is authorized at all. Plans also carry `cautions`, HubSpot behaviours that
bite at that endpoint (full-replace PUTs, merge IDs, GDPR blocklisting and so on).
"""
import hashlib
import json
import os
import re
from pathlib import Path
from urllib.parse import quote
from . import catalog, transport

DESTRUCTIVE = re.compile(r'(^|[-/])(archive|gdpr-delete|merge|purge|batch/archive|delete)([-/]|$)', re.I)
IRREVERSIBLE = re.compile(r'(gdpr-delete|merge|purge)', re.I)
# Reaches people, the public web or money. Matched on the documented path.
EXTERNAL = re.compile(
    r'/(publish|push-live|schedule|unsubscribe-all|enroll)(/|$)'
    r'|/publish/async$|/single-email/send$|/statuses/batch/write$'
    r'|/enrollments(/|$)|/run/enroll/|/workflows-runs/[^/]+/run$'
    r'|/threads/\{threadId\}/messages$'
    r'|/contracts/\{contractId\}/(pause|renew|terminate|resume|renewal-quotes)$|/changes/\{changeId\}/accept$'
    r'|/actions/retry/async$|/subscriptions/crm/\{objectId\}/(cancel|pause|unpause)$', re.I)
CAUTIONS = [
    (lambda op: op['method'] == 'PUT', 'PUT is a full replace in several HubSpot APIs (v4 flows, sequences, pipelines, association labels): '
     'GET the current object first, change only what you mean to, and send everything back. Fields left out are removed or reset without an error.'),
    (lambda op: '/automation/v4/' in op['path'], 'v4 APIs become unsupported on 30 Mar 2027. Legacy workflows built in the old tool are only reachable through v4 until they '
     'are migrated to the Agent Hub builder; keep a JSON backup of every flow you change.'),
    (lambda op: '/automation/v4/flows' in op['path'] and op['method'] in ('POST', 'PUT'), 'Create and update flows with isEnabled false, check the workflow in the UI, then turn it on. '
     'A PUT needs the newest revisionId; strip createdAt, updatedAt and dataSources from the GET copy.'),
    (lambda op: op['path'].endswith('/gdpr-delete'), 'Permanent. Deletes the record and its associated content; an email address that is not found is '
     'blocklisted. HubSpot notes this endpoint rejects user-level OAuth tokens.'),
    (lambda op: op['path'].endswith('/merge'), 'No unmerge API. Until 1 Mar 2027 a merge gives the surviving record a new ID unless the account joined the '
     'Primary ID Preservation beta; from 1 Mar 2027 the primary ID is kept. Read both records and their associations first.'),
    (lambda op: op['method'] == 'DELETE' and op['path'].endswith('/memberships'), 'Removes every member of the segment. Use memberships/remove for specific records.'),
    (lambda op: '/automation/sequences/' in op['path'], 'The sequences API is documented for user-level apps only (not account-level apps or service keys); the user needs a '
     'Sales or Service Hub Professional or Enterprise seat. Enrollment sends real email: 1,000 enrollments per inbox per day.'),
    (lambda op: op['path'].endswith('/search'), 'Search caps at 10,000 results per query and 5 requests per second per account, and new writes take a few moments to '
     'appear. Never use search to confirm a write you just made: read the record by ID.'),
    (lambda op: '/marketing/emails/' in op['path'] and op['path'].endswith('/publish'), 'Publishing sends or schedules the email to real recipients. Send a test to an internal '
     'address first; publish needs Marketing Hub Enterprise or the transactional email add-on.'),
]


def resolve(node, spec, depth=0):
    while isinstance(node, dict) and '$ref' in node and depth < 40:
        ref = node['$ref']
        if not ref.startswith('#/'):
            raise ValueError('External schema reference not supported: ' + ref)
        value = spec
        for part in ref[2:].split('/'):
            value = value[part.replace('~1', '/').replace('~0', '~')]
        node = value; depth += 1
    return node

def validate(value, schema, spec, label='body', depth=0, notes=None):
    """Type and enum mismatches raise. Missing body fields only add notes: HubSpot's specs mark fields such as
    `after`, `sorts` and `associations` required even though the API accepts requests without them."""
    if depth > 30:
        return
    schema = resolve(schema, spec)
    if not isinstance(schema, dict):
        return
    for sub in schema.get('allOf', []):
        validate(value, sub, spec, label, depth + 1, notes)
    if value is None and schema.get('nullable'):
        return
    types = {'object': dict, 'array': list, 'string': str, 'integer': int, 'number': (int, float), 'boolean': bool}
    kind = schema.get('type')
    if kind in types and (not isinstance(value, types[kind]) or (kind in ('integer', 'number') and isinstance(value, bool))):
        raise ValueError(f'{label} must be {kind}')
    if 'enum' in schema and value not in schema['enum']:
        raise ValueError(f'{label} must be one of {schema["enum"][:25]}')
    if isinstance(value, dict):
        for key in schema.get('required', []):
            if key not in value:
                if notes is None:
                    raise ValueError(f'{label}.{key} is required')
                notes.append(f'{label}.{key} is marked required in the spec (HubSpot often accepts it omitted)')
        for key, sub in schema.get('properties', {}).items():
            if key in value:
                validate(value[key], sub, spec, f'{label}.{key}', depth + 1, notes)
    if isinstance(value, list) and 'items' in schema:
        for i, item in enumerate(value[:500]):
            validate(item, schema['items'], spec, f'{label}[{i}]', depth + 1, notes)

def classify(op):
    text = ' '.join((op['path'], op['summary'] or '', op['id']))
    destructive = op['method'] == 'DELETE' or bool(DESTRUCTIVE.search(op['path'])) or bool(re.search(r'\b(archive|delete|merge|purge)\b', op['summary'] or '', re.I))
    write = op['method'] != 'GET' and not op['path'].endswith('/search') and not re.search(r'/(batch/)?read$', op['path'])
    return dict(write=write, destructive=destructive, irreversible=bool(IRREVERSIBLE.search(text)),
                external=write and bool(EXTERNAL.search(op['path'])))

def digest(plan):
    material = json.dumps({k: plan[k] for k in ('operation', 'method', 'path', 'query', 'body', 'files')}, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(material.encode()).hexdigest()[:16]

def prepare(operation_id, path_params=None, query=None, body=None, files=None, portal_id=None):
    for name, value in (('path_params', path_params), ('query', query), ('files', files)):
        if value is not None and not isinstance(value, dict):
            raise ValueError(name + ' must be an object')
    op = catalog.get(operation_id); spec, raw_op, shared = catalog.spec_operation(op)
    path_params = dict(path_params or {}); query = dict(query or {}); path = op['path']
    portal = portal_id or os.environ.get('HSHUB_PORTAL_ID', '')
    for raw in shared + raw_op.get('parameters', []):
        param = resolve(raw, spec); name = param.get('name'); where = param.get('in')
        values = path_params if where == 'path' else query if where == 'query' else None
        if values is None:
            continue
        if name in ('portalId', 'hubId') and name not in values and portal:
            values[name] = portal
        if param.get('required') and name not in values:
            raise ValueError(f'Required {where} parameter: {name}')
        if name in values:
            validate(values[name], param.get('schema', {}), spec, f'{where}.{name}')
    for key in re.findall(r'\{([^}]+)\}', path):
        if key not in path_params:
            raise ValueError('Required path parameter: ' + key)
        if not str(path_params[key]):
            raise ValueError('Empty path parameter: ' + key)
        path = path.replace('{' + key + '}', quote(str(path_params[key]), safe=''))
    transport.validate_path(path)
    request_body = resolve(raw_op.get('requestBody') or {}, spec)
    content = request_body.get('content', {}) if isinstance(request_body, dict) else {}
    if request_body.get('required') and body is None and not files:
        raise ValueError('Request body is required (inspect it with: hshub schema ' + operation_id + ')')
    content_type = 'application/json'
    if content and content_type not in content:
        content_type = next(iter(content))
    if content_type not in ('application/json', 'application/x-www-form-urlencoded', 'multipart/form-data'):
        if content_type.startswith('application/') and content_type.endswith('json'):
            content_type = 'application/json'
        else:
            raise ValueError('Unsupported content type: ' + content_type)
    if files and content_type != 'multipart/form-data':
        raise ValueError('Files require a documented multipart operation')
    file_paths = {}
    for key, paths in (files or {}).items():
        entries = paths if isinstance(paths, list) else [paths]
        if not entries or not all(isinstance(p, str) for p in entries):
            raise ValueError('Each files value must be a path string or a list of path strings')
        file_paths[key] = []
        for entry in entries:
            p = Path(entry).expanduser().resolve()
            if not p.is_file():
                raise ValueError('Upload file does not exist: ' + entry)
            file_paths[key].append(str(p))
    notes = []
    if body is not None:
        if not content:
            raise ValueError('This operation does not document a request body')
        if content_type == 'multipart/form-data' and not isinstance(body, dict):
            raise ValueError('Multipart body must be an object of form fields')
        if content_type != 'multipart/form-data':
            validate(body, content.get(content_type, {}).get('schema', {}), spec, notes=notes)
    kind = classify(op)
    plan = dict(spec_notes=notes[:20], operation=operation_id, method=op['method'], path=path, query=query, body=body, content_type=content_type,
                files=file_paths, scopes=op['scopes'], track=op['track'], auth_required=op['auth'], **kind)
    if op['track'] == 'beta' or op['version'].endswith('-beta'):
        plan['warning'] = 'Beta (developer preview) API: shapes and responses may change; prefer the latest track for production.'
    cautions = [text for test, text in CAUTIONS if test(op)]
    if cautions:
        plan['cautions'] = cautions
    if kind['destructive'] or kind['external']:
        label = 'Destructive' if kind['destructive'] else 'External (reaches customers, the public web or money)'
        plan['confirm_digest'] = digest(plan)
        plan['confirm_hint'] = label + ': re-run with execute and confirm=' + plan['confirm_digest'] + ' only if the task authorizes it.'
    return plan

def call(operation_id, path_params=None, query=None, body=None, execute=False, files=None, confirm=None, portal_id=None):
    plan = prepare(operation_id, path_params, query, body, files, portal_id)
    if not execute:
        return dict(dry_run=True, request=plan)
    if (plan['destructive'] or plan['external']) and confirm != plan.get('confirm_digest'):
        kind = 'Destructive' if plan['destructive'] else 'External'
        raise ValueError(kind + ' operation: pass confirm=' + plan['confirm_digest'] + ' from a dry run of this exact request')
    result = transport.request(plan['method'], plan['path'], params=plan['query'], body=plan['body'], content_type=plan['content_type'],
                               files=plan['files'], auth_required=plan['auth_required'])
    return dict(dry_run=False, operation=operation_id, result=result)
