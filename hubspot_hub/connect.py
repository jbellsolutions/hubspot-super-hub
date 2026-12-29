"""Save HubSpot credentials privately: a hidden terminal prompt, or the key the user just copied.

Never pass a token as a command argument and never ask for one in chat. The clipboard path lets a
non-technical user click Copy in HubSpot and have the agent save the key without ever seeing it.
"""
import getpass
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from .paths import credentials_path

APP_HOSTS = ('app.hubspot.com', 'app-eu1.hubspot.com', 'app-na2.hubspot.com', 'app-na3.hubspot.com', 'app-ap1.hubspot.com')
TOKEN_SHAPE = re.compile(r'pat-[a-z0-9]{2,6}-[A-Za-z0-9-]{8,200}')  # service keys and private app tokens: pat-na1-...

def save_credentials(token, portal_id, path=None, app_host=None):
    token = token.strip(); portal_id = portal_id.strip()
    if not token or any(c in token for c in '\r\n\x00 '):
        raise ValueError('A nonempty, single-line token is required')
    if portal_id and not re.fullmatch(r'\d{1,12}', portal_id):
        raise ValueError('The portal (Hub) ID is the number shown in your HubSpot account menu, e.g. 12345678')
    if app_host and app_host not in APP_HOSTS:
        raise ValueError('Unexpected HubSpot app host')
    path = Path(path or credentials_path())
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    fd, temp = tempfile.mkstemp(prefix='.credentials-', dir=path.parent)
    try:
        with os.fdopen(fd, 'w') as handle:
            handle.write('HSHUB_TOKEN=' + token + '\n')
            if portal_id: handle.write('HSHUB_PORTAL_ID=' + portal_id + '\n')
            if app_host: handle.write('HSHUB_APP_HOST=' + app_host + '\n')
        os.chmod(temp, 0o600)
        Path(temp).replace(path)
    finally:
        if Path(temp).exists():
            Path(temp).unlink()
    return path

def read_saved(path=None):
    values = {}
    path = Path(path or credentials_path())
    if path.exists():
        for line in path.read_text().splitlines():
            key, sep, val = line.partition('=')
            if sep:
                values[key.strip()] = val.strip()
    return path, values

def set_portal(portal_id, credentials_file=None):
    """Record the Hub ID the user read in HubSpot (account name, upper right). The saved key stays as it is and is never shown."""
    path, values = read_saved(credentials_file)
    if not values.get('HSHUB_TOKEN'):
        raise SystemExit('No saved HubSpot key yet, so there is nothing to attach a Hub ID to. Run hshub connect --from-clipboard first.')
    save_credentials(values['HSHUB_TOKEN'], str(portal_id), path, values.get('HSHUB_APP_HOST') or None)
    print(json.dumps(dict(saved_to=str(path), saved_portal_id=str(portal_id).strip(),
                          next='Dashboard links now open in this account. Run hshub whoami to check the key still works.'), indent=2))
    return 0

def connect(credentials_file=None):
    if not sys.stdin.isatty():
        raise SystemExit('hshub connect needs an interactive terminal (the token is read with a hidden prompt).')
    print('Paste a HubSpot service key (Development > Keys > Service keys; Super Admin or Developer tools permission),')
    print('a project app access token,')
    print('or an existing legacy private app token. Input is hidden and is never echoed or logged.')
    token = getpass.getpass('HubSpot token: ')
    portal = input('Portal (Hub) ID, from the account menu [optional]: ').strip()
    host = input('App host [app.hubspot.com; EU accounts use app-eu1.hubspot.com]: ').strip() or None
    path = save_credentials(token, portal, credentials_file, host)
    print('Credentials saved privately to ' + str(path) + ' (mode 0600).')
    print('Reconnect the agent MCP tools to load them, then run: hshub whoami. No HubSpot API requests were made.')
    return 0

def _clipboard_tools():
    system = platform.system()
    if system == 'Darwin':
        return [['pbpaste']], [['pbcopy']]
    if system == 'Windows':
        return ([['powershell', '-NoProfile', '-Command', 'Get-Clipboard -Raw']],
                [['powershell', '-NoProfile', '-Command', 'Set-Clipboard -Value $null']])
    return ([['wl-paste', '--no-newline'], ['xclip', '-selection', 'clipboard', '-o'], ['xsel', '--clipboard', '--output']],
            [['wl-copy', '--clear'], ['xclip', '-selection', 'clipboard', '-i'], ['xsel', '--clipboard', '--input']])

def read_clipboard():
    for cmd in _clipboard_tools()[0]:
        if shutil.which(cmd[0]):
            try:
                r = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
            except (OSError, subprocess.TimeoutExpired):
                continue
            if r.returncode == 0:
                return r.stdout or ''
    raise SystemExit('Could not read the clipboard on this computer. Run `hshub connect` in a terminal instead (hidden prompt).')

def clear_clipboard():
    for cmd in _clipboard_tools()[1]:
        if shutil.which(cmd[0]):
            try:
                subprocess.run(cmd, input='', capture_output=True, text=True, timeout=10)
                return True
            except (OSError, subprocess.TimeoutExpired):
                continue
    return False

def looks_like_token(value):
    return bool(TOKEN_SHAPE.fullmatch(value or ''))

def connect_from_clipboard(credentials_file=None, portal_id='', app_host=None, verify=True):
    """Save the key the user copied in HubSpot. The key is never printed, logged or returned."""
    value = read_clipboard().strip()
    if not looks_like_token(value):
        raise SystemExit("The clipboard does not hold a HubSpot service key (they start with pat-), so nothing was saved or sent, and "
                         "nothing from the clipboard was shown. In HubSpot, open the key, click Show, then Copy, and run this again. "
                         "For another kind of token, run hshub connect in a terminal (hidden prompt).")
    path = save_credentials(value, portal_id or '', credentials_file, app_host)
    report = dict(saved_to=str(path), file_mode='0600', clipboard_cleared=clear_clipboard())
    status = 0
    if verify:
        from .bootstrap import load_env
        load_env(path, override=True)
        from .account import whoami
        who = whoami(); report['whoami'] = who
        if who.get('connected'):
            host = who.get('ui_domain') if who.get('ui_domain') in APP_HOSTS else app_host
            save_credentials(value, str(who.get('portal_id') or portal_id or ''), path, host)
            report['saved_portal_id'] = who.get('portal_id') or portal_id or None
            if who.get('account_details_readable') is False:
                report['next'] = who.get('next')
            else:
                report['next'] = 'Tell the user which HubSpot account this is (Hub ID %s) and confirm it is the right one before any change.' % who.get('portal_id')
        else:
            status = 1
            report['next'] = 'The key was saved but HubSpot did not accept it: ' + str(who.get('hint'))
    print(json.dumps(report, indent=2))
    return status
