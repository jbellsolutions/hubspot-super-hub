"""Shared locations. The package is usable from a read-only checkout or plugin cache."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(os.environ.get('HSHUB_KNOWLEDGE_DIR') or str(ROOT / 'knowledge'))
PKG_DATA = Path(__file__).resolve().parent / 'data'

def _base(name, default):
    value = os.environ.get(name, '').strip()
    return Path(value) if value and os.path.isabs(value) else Path.home() / default

def config_dir():
    return _base('XDG_CONFIG_HOME', '.config') / 'hubspot-super-hub'

def credentials_path():
    return config_dir() / 'credentials.env'

def cache_dir():
    return _base('XDG_CACHE_HOME', '.cache') / 'hubspot-super-hub'

def index_path():
    """Search index: next to the knowledge archive when writable, else in the user cache."""
    explicit = os.environ.get('HSHUB_INDEX_PATH')
    if explicit:
        return Path(explicit)
    local = DATA / 'search.sqlite3'
    if local.exists() or os.access(DATA, os.W_OK):
        return local
    return cache_dir() / 'search.sqlite3'
