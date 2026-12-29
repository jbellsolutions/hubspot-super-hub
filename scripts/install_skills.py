#!/usr/bin/env python3
"""Copy the portable hubspot-* skills into an agent's skills folder (never overwrites silently)."""
import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DESTINATIONS = {'claude': Path.home() / '.claude' / 'skills', 'hermes': Path.home() / '.hermes' / 'skills',
                'codex': Path.home() / '.codex' / 'skills'}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--agent', choices=sorted(DESTINATIONS), default='claude')
    ap.add_argument('--destination', type=Path, help='Custom skills directory (overrides --agent)')
    ap.add_argument('--replace', action='store_true', help="Explicitly replace this bundle's existing skill folders")
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    dest = a.destination or DESTINATIONS[a.agent]
    sources = sorted(p for p in (ROOT / 'skills').glob('hubspot-*') if (p / 'SKILL.md').exists())
    for s in sources:
        if (dest / s.name).exists() and not a.replace:
            ap.error(f'{dest / s.name} exists; inspect it, then rerun with --replace')
    for s in sources:
        target = dest / s.name
        print(f'{s} -> {target}')
        if a.dry_run:
            continue
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(s, target)
        ref = target / 'references' / 'installation.md'; ref.parent.mkdir(exist_ok=True)
        ref.write_text(f'# Installed HubSpot Super Hub\n\nCLI: `{ROOT}/hshub`\n\nRepository: `{ROOT}`\n\n'
                       'Use the absolute CLI path if `hshub` is not on PATH. Keep the repository and its knowledge folder together.\n')
    print(f'{len(sources)} skills {"would be " if a.dry_run else ""}installed to {dest}')

if __name__ == '__main__':
    main()
