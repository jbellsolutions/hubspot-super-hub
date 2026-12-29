#!/usr/bin/env python3
"""One-step installer for HubSpot Super Hub. Safe to run again: it updates in place.

    python3 install.py                  # Claude Code (default)
    python3 install.py --agent codex    # or hermes, or none
    python3 install.py --hubspot-mcp    # also add HubSpot's official MCP connector to Claude Code
    python3 install.py --json           # machine-readable report only

Everything happens on this computer: no downloads, no prompts, no sudo, no pip.
  1. Checks Python 3.9+ with SQLite full-text search.
  2. Builds the local search index (playbooks, videos, skills, API catalog, HubSpot doc links).
  3. Copies the hubspot-* skills into the agent's skills folder (replaces only copies it installed).
  4. Registers the hshub MCP server with Claude Code when the `claude` command is available.
  5. Runs a self-test and prints a short report.

Overrides for tests and unusual setups: HSHUB_INSTALL_HOME (home folder used for skills),
HSHUB_SKILLS_DIR (exact skills folder), HSHUB_MCP_SCOPE (user, local or project),
HSHUB_CLAUDE_BIN (path to the claude command).
"""
import argparse
import json
import os
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MARKER = '.installed-by-hubspot-super-hub'
SERVER_NAME = 'hubspot-super-hub'
HUBSPOT_MCP_NAME = 'hubspot'
HUBSPOT_MCP_URL = 'https://mcp.hubspot.com/anthropic'
MIN_PYTHON = (3, 9)

INSTALLATION_NOTE = """# Installed HubSpot Super Hub

- CLI on this computer: `{cmd}` (use this full path; `hshub` may not be on PATH)
- Repository: `{root}` (keep it; the skills read its knowledge folder)
- Agent hand-off spec: `{root}/AGENTS.md` (install, connect HubSpot, first jobs, rules)
- MCP server: the same CLI with the argument `mcp`, registered with Claude Code as `hubspot-super-hub`.
  Its tools are named `hubspot_*`. HubSpot's own remote MCP server (`hubspot`) is a different server
  with tools such as `search_crm_objects` and `manage_crm_objects`.
- Update: `git -C "{root}" pull --ff-only` then `python3 "{root}/install.py"`

Credentials: the user copies a HubSpot service key (Development > Keys > Service keys), then
`{cmd} connect --from-clipboard` saves it privately and checks which account it reaches.
Never ask for a key in chat and never pass one as a command argument. `{cmd} whoami` proves the account.
"""


def version():
    text = (ROOT / 'hubspot_hub' / '__init__.py').read_text(encoding='utf-8')
    return text.split("__version__ = '", 1)[-1].split("'", 1)[0]


def home():
    return Path(os.environ.get('HSHUB_INSTALL_HOME') or str(Path.home())).expanduser()


def skills_destination(agent, explicit=None):
    if explicit:
        return Path(explicit).expanduser()
    if os.environ.get('HSHUB_SKILLS_DIR'):
        return Path(os.environ['HSHUB_SKILLS_DIR']).expanduser()
    return {'claude': home() / '.claude' / 'skills', 'codex': home() / '.codex' / 'skills',
            'hermes': home() / '.hermes' / 'skills'}.get(agent)


def cli_command():
    """How an agent or MCP client starts hshub on this computer."""
    if os.name == 'nt':
        return [sys.executable, str(ROOT / 'hshub.py')]
    return [str(ROOT / 'hshub')]


def shown(cmd):
    return ' '.join('"' + c + '"' if ' ' in c else c for c in cmd)


def check_python():
    problems = []
    if sys.version_info < MIN_PYTHON:
        problems.append('Python %d.%d or newer is needed (this is %s).' % (MIN_PYTHON + (sys.version.split()[0],)))
    try:
        c = sqlite3.connect(':memory:'); c.execute('CREATE VIRTUAL TABLE t USING fts5(x)'); c.close()
    except sqlite3.Error:
        problems.append("This Python's SQLite lacks FTS5 full-text search. Use the python3 that ships with macOS or python.org.")
    return problems


def make_executable():
    if os.name == 'nt':
        return
    for name in ('hshub', 'install.sh', 'install.py', 'hshub.py'):
        p = ROOT / name
        if p.exists():
            p.chmod(p.stat().st_mode | 0o755)  # zip downloads drop the executable bit


def install_skills(dest, replace_foreign=False, dry_run=False):
    sources = sorted(p for p in (ROOT / 'skills').glob('hubspot-*') if (p / 'SKILL.md').exists())
    installed, skipped = [], []
    for s in sources:
        target = dest / s.name
        if target.exists() and not (target / MARKER).exists() and not replace_foreign:
            skipped.append(str(target))  # someone else's folder with the same name: leave it alone
            continue
        installed.append(str(target))
        if dry_run:
            continue
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(s, target, ignore=shutil.ignore_patterns('__pycache__', '.DS_Store'))
        ref = target / 'references' / 'installation.md'; ref.parent.mkdir(exist_ok=True)
        ref.write_text(INSTALLATION_NOTE.format(cmd=shown(cli_command()), root=ROOT), encoding='utf-8')
        (target / MARKER).write_text(json.dumps({'repository': str(ROOT), 'version': version()}) + '\n', encoding='utf-8')
    return installed, skipped


def find_claude():
    explicit = os.environ.get('HSHUB_CLAUDE_BIN')
    if explicit:
        return explicit if Path(explicit).exists() else None
    found = shutil.which('claude')
    if found:
        return found
    for p in (Path.home() / '.local' / 'bin' / 'claude', Path.home() / '.claude' / 'local' / 'claude',
              Path('/opt/homebrew/bin/claude'), Path('/usr/local/bin/claude')):
        if p.exists():
            return str(p)
    return None


def _run(cmd, timeout=90):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return r.returncode, ((r.stdout or '') + (r.stderr or '')).strip()[-600:]
    except (OSError, subprocess.TimeoutExpired) as exc:
        return 1, str(exc)


def register_claude_mcp(claude, scope, hubspot=False):
    """Register this toolkit's MCP server (and optionally HubSpot's connector) with Claude Code."""
    results = []
    _run([claude, 'mcp', 'remove', '-s', scope, SERVER_NAME])  # our own entry: replace it so the path stays current
    code, out = _run([claude, 'mcp', 'add', '-s', scope, SERVER_NAME, '--'] + cli_command() + ['mcp'])
    results.append(dict(name=SERVER_NAME, ok=code == 0, scope=scope, detail=None if code == 0 else out))
    if hubspot:
        exists, _ = _run([claude, 'mcp', 'get', HUBSPOT_MCP_NAME])
        if exists == 0:
            results.append(dict(name=HUBSPOT_MCP_NAME, ok=True, scope=scope, detail='already configured; left unchanged'))
        else:
            code, out = _run([claude, 'mcp', 'add', '-s', scope, '--transport', 'http', HUBSPOT_MCP_NAME, HUBSPOT_MCP_URL])
            results.append(dict(name=HUBSPOT_MCP_NAME, ok=code == 0, scope=scope, detail=None if code == 0 else out,
                                next_step='The user types /mcp in Claude Code, picks hubspot, chooses Authenticate and approves in the browser.'))
    return results


def link_cli():
    if os.name == 'nt':
        return None
    target = home() / '.local' / 'bin' / 'hshub'
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() or target.is_symlink():
        return str(target) if target.resolve() == (ROOT / 'hshub').resolve() else None
    target.symlink_to(ROOT / 'hshub')
    return str(target)


def self_test():
    sys.path.insert(0, str(ROOT))
    from hubspot_hub import catalog, knowledge, library
    checks = {}
    checks['docs_search'] = len(knowledge.search('import contacts from a spreadsheet', limit=5))
    checks['playbook_search'] = len(knowledge.search('lifecycle stage best practices', kind='playbook', limit=3))
    checks['routing'] = bool(library.route('merge duplicate contacts').get('matches'))
    checks['api_operations'] = len(catalog.all_operations())
    msgs = [{'jsonrpc': '2.0', 'id': 1, 'method': 'initialize', 'params': {'protocolVersion': '2025-06-18'}},
            {'jsonrpc': '2.0', 'id': 2, 'method': 'tools/list'}]
    try:
        p = subprocess.run(cli_command() + ['mcp'], input='\n'.join(json.dumps(m) for m in msgs) + '\n',
                           capture_output=True, text=True, timeout=120)
        checks['mcp_tools'] = len(json.loads(p.stdout.strip().splitlines()[-1])['result']['tools'])
    except (OSError, ValueError, KeyError, IndexError, subprocess.TimeoutExpired) as exc:
        checks['mcp_tools'] = 0; checks['mcp_error'] = str(exc)[:300]
    passed = checks['docs_search'] > 0 and checks['playbook_search'] > 0 and checks['routing'] and checks['api_operations'] > 1000 and checks['mcp_tools'] >= 11
    return passed, checks


def main(argv=None):
    ap = argparse.ArgumentParser(description='Install HubSpot Super Hub for an AI agent (safe to rerun).')
    ap.add_argument('--agent', choices=['claude', 'codex', 'hermes', 'none'], default='claude')
    ap.add_argument('--skills-dir', help='Install the skills into this folder instead')
    ap.add_argument('--replace', action='store_true', help='Also replace same-named skill folders this installer did not create')
    ap.add_argument('--no-mcp', action='store_true', help='Do not register the MCP server with Claude Code')
    ap.add_argument('--hubspot-mcp', action='store_true', help="Also add HubSpot's official MCP connector to Claude Code")
    ap.add_argument('--link', action='store_true', help='Put an hshub command in ~/.local/bin')
    ap.add_argument('--json', action='store_true', help='Print only the JSON report')
    a = ap.parse_args(argv)
    if os.name == 'nt' and not sys.flags.utf8_mode:  # Windows: rerun in UTF-8 mode so every file reads the same way
        return subprocess.call([sys.executable, '-X', 'utf8', str(Path(__file__).resolve())] + list(sys.argv[1:] if argv is None else argv))

    report = dict(toolkit='hubspot-super-hub', version=version(), repository=str(ROOT), python=sys.version.split()[0], problems=check_python())
    if report['problems']:
        print(json.dumps(report, indent=2)); return 2
    make_executable()
    sys.path.insert(0, str(ROOT))
    from hubspot_hub import knowledge
    report['search_index_entries'] = knowledge.rebuild()
    report['cli'] = shown(cli_command())

    dest = skills_destination(a.agent, a.skills_dir)
    if dest:
        dest.mkdir(parents=True, exist_ok=True)
        installed, skipped = install_skills(dest, a.replace)
        report['skills'] = dict(folder=str(dest), installed=len(installed), skipped_existing=skipped)
        if skipped:
            report['problems'].append('Skipped skill folders that this installer did not create: ' + ', '.join(skipped) + ' (rerun with --replace to overwrite them).')
    if a.agent == 'claude' and not a.no_mcp:
        claude = find_claude()
        if claude:
            scope = os.environ.get('HSHUB_MCP_SCOPE', 'user')
            report['claude_mcp'] = register_claude_mcp(claude, scope, a.hubspot_mcp)
            for r in report['claude_mcp']:
                if not r['ok']:
                    report['problems'].append('Could not register MCP server %s with Claude Code: %s' % (r['name'], r['detail']))
        else:
            report['claude_mcp'] = 'claude command not found; register manually: claude mcp add -s user %s -- %s mcp' % (SERVER_NAME, shown(cli_command()))
    if a.link:
        report['linked'] = link_cli()

    passed, checks = self_test()
    report['self_test'] = dict(passed=passed, **checks)
    if not passed:
        report['problems'].append('Self-test failed; see self_test.')
    report['next'] = ('Agent: read %s and follow sections 3 to 6. Skills and MCP tools load in new sessions; '
                      'in this session run the CLI by its full path.' % (ROOT / 'AGENTS.md'))

    if a.json:
        print(json.dumps(report, indent=2))
    else:
        mcp = report.get('claude_mcp')
        mcp_line = ('registered with Claude Code (start a new session to load it)' if isinstance(mcp, list) and all(r['ok'] for r in mcp)
                    else mcp if isinstance(mcp, str) else 'not registered' if mcp is None else 'see problems')
        lines = ['', 'HubSpot Super Hub %s is installed.' % report['version'],
                 '  Search index: %s entries (playbooks, videos, skills, API catalog, HubSpot doc links)' % report['search_index_entries'],
                 '  Skills: %s' % ('%d installed to %s' % (report['skills']['installed'], report['skills']['folder']) if 'skills' in report else 'not installed (--agent none)'),
                 '  MCP server: %s' % mcp_line,
                 '  Self-test: %s (docs search, routing, %d API operations, MCP server with %d tools)' % (
                     'passed' if passed else 'FAILED', checks['api_operations'], checks['mcp_tools']),
                 '  HubSpot account: not connected by the installer (see AGENTS.md section 4)',
                 '  CLI: ' + report['cli'], '', report['next'], '', 'Report: ' + json.dumps(report)]
        print('\n'.join(lines))
    return 0 if not report['problems'] else 1


if __name__ == '__main__':
    sys.exit(main())
