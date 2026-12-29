"""Shared locations. The package is usable from a read-only checkout or plugin cache."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(os.environ.get('HSHUB_KNOWLEDGE_DIR', str(ROOT / 'knowledge')))
PKG_DATA = Path(__file__).resolve().parent / 'data'

def config_dir():
    return Path(os.environ.get('XDG_CONFIG_HOME', str(Path.home() / '.config'))) / 'hubspot-super-hub'

def credentials_path():
    return config_dir() / 'credentials.env'

def cache_dir():
    return Path(os.environ.get('XDG_CACHE_HOME', str(Path.home() / '.cache'))) / 'hubspot-super-hub'

def index_path():
    """Search index: next to the knowledge archive when writable, else in the user cache."""
    explicit = os.environ.get('HSHUB_INDEX_PATH')
    if explicit:
        return Path(explicit)
    local = DATA / 'search.sqlite3'
    if local.exists() or os.access(DATA, os.W_OK):
        return local
    return cache_dir() / 'search.sqlite3'
