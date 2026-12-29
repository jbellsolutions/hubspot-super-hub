"""Dashboard deep links so a browser agent opens the right HubSpot page instead of hunting menus.

Routes come from hubspot_hub/data/dashboard_pages.json, built from HubSpot's knowledge
base and developer docs and graded documented / community / inferred. They are not
live-verified per account: after loading, confirm the page heading and the account name
and Hub ID in the account menu, and fall back to the menu path if a route redirects.
"""
import json
import os
import re
from urllib.parse import quote
from .paths import PKG_DATA

APP_HOSTS = ('app.hubspot.com', 'app-eu1.hubspot.com', 'app-na2.hubspot.com', 'app-na3.hubspot.com', 'app-ap1.hubspot.com')
_cache = {}

def data():
    if 'map' not in _cache:
        p = PKG_DATA / 'dashboard_pages.json'
        _cache['map'] = json.loads(p.read_text()) if p.exists() else {'pages': [], 'object_type_ids': {}}
    return _cache['map']

def app_host(host=None):
    host = (host or os.environ.get('HSHUB_APP_HOST') or 'app.hubspot.com').strip().lower().removeprefix('https://').rstrip('/')
    if host not in APP_HOSTS:
        raise ValueError('App host must be one of: ' + ', '.join(APP_HOSTS))
    return host

def object_type_id(name_or_id):
    if not name_or_id:
        return None
    if re.fullmatch(r'\d+-\d+', str(name_or_id)):
        return str(name_or_id)
    ids = data().get('object_type_ids', {})
    key = str(name_or_id).lower().replace(' ', '_')
    for k, v in ids.items():
        if k.lower().replace(' ', '_') in (key, key.rstrip('s'), key + 's'):
            return v
    raise ValueError('Unknown object type; use an ID like 0-1 or one of: ' + ', '.join(sorted(ids)))

def find(query):
    q = query.lower().split()
    out = []
    for p in data().get('pages', []):
        hay = ' '.join(str(p.get(k, '')) for k in ('key', 'title', 'menu_path', 'skill', 'docs_query')).lower()
        if all(t in hay for t in q):
            out.append(p)
    return out

def pages():
    return [dict(page=p['key'], title=p.get('title'), menu_path=p.get('menu_path'), skill=p.get('skill'), needs=p.get('needs', []),
                 confidence=p.get('confidence')) for p in sorted(data().get('pages', []), key=lambda x: x['key'])]

def page(page, resource_id=None, portal_id=None, object_type=None, host=None, docs=3):
    match = next((p for p in data().get('pages', []) if p['key'] == page), None)
    if not match:
        near = [p['key'] for p in find(page.replace('_', ' '))][:12]
        raise ValueError('Unknown page. ' + ('Close matches: ' + ', '.join(near) if near else 'List pages with: hshub open'))
    portal = str(portal_id or os.environ.get('HSHUB_PORTAL_ID', '')).strip()
    url = match['url']
    fills = {'{host}': app_host(host), '{portal}': portal}
    missing_portal = False
    if '{portal}' in url and not re.fullmatch(r'\d{1,12}', portal):
        if match.get('universal_url'):
            url = match['universal_url']  # app.hubspot.com/l/... picks the signed-in user's account
        else:
            missing_portal = True
    if missing_portal:
        app_host(host)  # still validate an explicit host
        result = dict(page=match['key'], title=match.get('title'), url=None, menu_path=match.get('menu_path'), skill=match.get('skill'),
                      confidence=match.get('confidence'), notes=match.get('notes'), needs_portal=True,
                      how_to_open='This page has no link that works without the account number. Guide the user by menu_path, or use '
                                  "HubSpot's search bar. The link fills in once HubSpot is connected (hshub connect --from-clipboard) "
                                  'or with --portal HUB_ID (the Hub ID in the account menu; HSHUB_PORTAL_ID also works).')
        if docs:
            result['help'] = _help(match, page, docs)
        return result
    if '{id}' in url:
        if not resource_id:
            raise ValueError(page + ' needs resource_id')
        fills['{id}'] = quote(str(resource_id), safe='')
    if '{objectTypeId}' in url:
        otid = object_type_id(object_type)
        if not otid:
            raise ValueError(page + ' needs object_type (e.g. contacts, deals or 2-12345)')
        fills['{objectTypeId}'] = otid
    for k, v in fills.items():
        url = url.replace(k, v)
    result = dict(page=match['key'], title=match.get('title'), url=url, menu_path=match.get('menu_path'), skill=match.get('skill'),
                  confidence=match.get('confidence'), notes=match.get('notes'),
                  verify='After loading, confirm the page heading and the account name and Hub ID in the account menu. '
                         'If redirected, blank or 404, navigate by menu_path. A missing menu can mean a missing seat, permission or tier.')
    if docs:
        result['help'] = _help(match, page, docs)
    return result

def _help(match, page, docs):
    try:
        from . import knowledge
        return [{k: r.get(k) for k in ('title', 'url', 'kind')}
                for r in knowledge.search(match.get('docs_query') or match.get('title') or page, docs, kind='kb', partial=False)]
    except Exception:
        return []
