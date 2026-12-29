#!/usr/bin/env bash
# Thin wrapper: finds Python 3.9+ and runs install.py (the real installer, which also works on Windows).
set -euo pipefail
cd "$(dirname "$0")"
for candidate in "${HSHUB_PYTHON:-}" python3 python3.14 python3.13 python3.12 python3.11 python3.10 python3.9 /usr/bin/python3 python; do
  [ -n "$candidate" ] || continue
  if command -v "$candidate" >/dev/null 2>&1 && "$candidate" -c 'import sys; assert sys.version_info >= (3, 9)' >/dev/null 2>&1; then
    exec "$candidate" install.py "$@"
  fi
done
# Windows: the py launcher is often the only working Python (python3 and python can be Microsoft Store stubs).
if command -v py >/dev/null 2>&1 && py -3 -c 'import sys; assert sys.version_info >= (3, 9)' >/dev/null 2>&1; then
  exec py -3 install.py "$@"
fi
echo "Python 3.9 or newer is needed. On a Mac, run python3 once and accept the developer tools install, then rerun. On Windows, ask the user before installing it: winget install -e --id Python.Python.3.12" >&2
exit 2
