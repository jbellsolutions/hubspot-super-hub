#!/usr/bin/env python3
"""Cross-platform entry point for Windows, or anywhere bash is missing: python3 hshub.py COMMAND ..."""
import os
import sys

if os.name == 'nt' and not sys.flags.utf8_mode:
    # Windows defaults to a legacy text encoding; rerun in UTF-8 mode (stdin and stdout are inherited, so MCP works).
    import subprocess
    sys.exit(subprocess.call([sys.executable, '-X', 'utf8', os.path.abspath(__file__)] + sys.argv[1:]))

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from hubspot_hub.bootstrap import main  # noqa: E402

if __name__ == '__main__':
    main()
