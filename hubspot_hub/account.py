"""Doctor (offline) and whoami (one read-only live call)."""
import os
import platform
import sqlite3
import sys
from . import catalog, knowledge, transport
from .paths import credentials_path, index_path

def _fts5():
    try:
        c = sqlite3.connect(':memory:'); c.execute('CREATE VIRTUAL TABLE t USING fts5(x)'); c.close(); return True
    except sqlite3.Error:
        return False

def doctor():
    ops = catalog.all_operations() if (catalog.DATA / 'operations.json').exists() or (catalog.DATA / 'upstream' / 'specs-index.json').exists() else []
    tracks = {t: sum(1 for o in ops if o['track'] == t) for t in catalog.TRACKS}
    from . import dashboard
    report = dict(
        token_configured=bool(transport.token()),
        token_source='HSHUB_TOKEN' if transport.token() else None,
        portal_id=os.environ.get('HSHUB_PORTAL_ID') or None,
        app_host=os.environ.get('HSHUB_APP_HOST') or 'app.hubspot.com (default)',
        api_host=transport.base_url(),
        credentials_file=str(credentials_path()) if credentials_path().exists() else None,
        api_operations=len(ops), operations_by_track=tracks, api_domains=len({o['domain'] for o in ops}),
        dashboard_pages=len(dashboard.data().get('pages', [])),
        knowledge=knowledge.status(), index_path=str(index_path()), sqlite_fts5=_fts5(),
        python=platform.python_version(), live_account_verified=False)
    if os.environ.get('HUBSPOT_ACCESS_TOKEN') and not transport.token():
        report['note'] = ('HUBSPOT_ACCESS_TOKEN is set (the Agent CLI admin-mode variable) but this hub only reads HSHUB_TOKEN. '
                          'Run hshub connect, or set HSHUB_TOKEN deliberately.')
    if sys.version_info < (3, 9):
        report['problem'] = 'Python 3.9+ is required'
    return report

HINTS = {401: 'Token rejected: expired, revoked, rotated or mistyped. Create or rotate a service key, then run: hshub connect',
         403: 'Token is valid but not allowed: missing scope, key restricted, or the account lacks the feature. Check the key scopes in Development > Keys > Service keys (or the app scopes).',
         404: 'Endpoint not found: check HSHUB_API_HOST and the API version path',
         429: 'Rate limited: wait and retry; see the rateLimit headers'}

def whoami():
    ops = [o for o in catalog.find('', 'account-info') if o['path'].endswith('/details')]
    path = ops[0]['path'] if ops else '/account-info/2026-09/details'
    try:
        res = transport.request('GET', path)
    except transport.APIError as exc:
        return dict(connected=False, http_status=exc.status, hint=HINTS.get(exc.status, 'Unexpected API response'))
    except ConnectionError:
        return dict(connected=False, hint='Network error reaching ' + transport.base_url())
    except ValueError as exc:
        return dict(connected=False, hint=str(exc))
    d = res.get('data') or {}
    out = dict(connected=True, portal_id=d.get('portalId'), account_type=d.get('accountType'), time_zone=d.get('timeZone'),
               currency=d.get('companyCurrency'), ui_domain=d.get('uiDomain'), data_hosting=d.get('dataHostingLocation'),
               rate_limit=res.get('rateLimit'))
    expected = os.environ.get('HSHUB_PORTAL_ID')
    if expected and d.get('portalId') and str(d.get('portalId')) != expected:
        out['portal_mismatch'] = f'Token belongs to portal {d.get("portalId")}, but HSHUB_PORTAL_ID is {expected}. Stop and confirm the intended account.'
    if d.get('uiDomain') and d.get('uiDomain') != os.environ.get('HSHUB_APP_HOST', 'app.hubspot.com'):
        out['app_host_hint'] = 'Set HSHUB_APP_HOST=' + d['uiDomain'] + ' so dashboard links use this account\'s data center.'
    return out
