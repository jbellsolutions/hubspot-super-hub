"""Load dotenv files as data (never shell code). Explicit files isolate tenants."""
import os
import re
import sys
from pathlib import Path
from .paths import ROOT, credentials_path

KEYS = ('HSHUB_TOKEN', 'HSHUB_PORTAL_ID', 'HSHUB_APP_HOST', 'HSHUB_API_HOST')
_STATE = dict(explicit=False, from_saved=False, mtime=None)

def load_env(path, override=False):
    for number, line in enumerate(Path(path).read_text().splitlines(), 1):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        if line.startswith('export '):
            line = line[7:]
        key, sep, value = line.partition('=')
        key = key.strip(); value = value.strip()
        if not sep or not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', key):
            raise ValueError(f'Invalid dotenv entry on line {number}')
        if value.startswith(('"', "'")):
            if len(value) < 2 or value[-1] != value[0]:
                raise ValueError(f'Unclosed dotenv quote on line {number}')
            value = value[1:-1]
        else:
            value = value.split(' #', 1)[0].rstrip()
        if override or not os.environ.get(key):
            os.environ[key] = value

def select_profile(args):
    """Apply --env-file / HSHUB_ENV_FILE, then the checkout .env, then the saved credentials."""
    explicit = None
    if '--env-file' in args:
        i = args.index('--env-file')
        if i + 1 >= len(args):
            sys.exit('--env-file requires a path')
        explicit = Path(args[i + 1]).expanduser(); del args[i:i + 2]
    chosen = explicit or (Path(os.environ['HSHUB_ENV_FILE']).expanduser() if os.environ.get('HSHUB_ENV_FILE') else None)
    _STATE.update(explicit=bool(chosen), from_saved=False, mtime=None)
    if chosen:
        # A tenant profile never inherits the parent's token or portal.
        for key in KEYS:
            os.environ.pop(key, None)
        if not chosen.exists():
            sys.exit('Environment file does not exist: ' + str(chosen))
        load_env(chosen, override=True)
        return args
    if (ROOT / '.env').exists():
        load_env(ROOT / '.env')
    # A token from the real environment or the checkout .env wins; otherwise the saved credentials own it.
    _STATE['from_saved'] = not os.environ.get('HSHUB_TOKEN')
    saved = credentials_path()
    if saved.exists():
        load_env(saved)
        _STATE['mtime'] = saved.stat().st_mtime_ns
    return args

def refresh_saved():
    """Reload the saved credentials if they changed since this process started (an MCP server lives for a whole
    session, and the user may connect HubSpot halfway through). Never applies to an explicitly chosen tenant file."""
    if _STATE['explicit'] or not _STATE['from_saved']:
        return False
    saved = credentials_path()
    try:
        mtime = saved.stat().st_mtime_ns
    except OSError:
        return False
    if mtime == _STATE['mtime']:
        return False
    load_env(saved, override=True)
    _STATE['mtime'] = mtime
    return True

def main():
    args = select_profile(sys.argv[1:])
    from .cli import main as cli_main
    sys.exit(cli_main(args))

if __name__ == '__main__':
    # `python -m hubspot_hub.bootstrap` (the hshub launcher) runs this file as __main__, a second copy of the module.
    # Run the canonical module so the state that refresh_saved() reads is the state select_profile() wrote.
    from hubspot_hub import bootstrap as _canonical
    _canonical.main()
